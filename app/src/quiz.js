// 出題と採点の仕組み（画面に依存しない部分）

import { shuffle } from "./util.js";

// feedback：問題ごとに「正解を表示」できるか（模試はできない）
export const MODES = {
  quick: { label: "クイック10問", feedback: true },
  drill: { label: "分野別ドリル", feedback: true },
  mock: { label: "本番形式の模試", feedback: false },
};

/**
 * まだ解いていない問題 → 前回まちがえた問題 → 前回正解した問題 の順に優先して並べる。
 * 同じ優先度の中はランダム。
 */
export function prioritize(questions, progress, random = Math.random) {
  const rank = (q) => {
    const p = progress[q.id];
    if (!p) return 0;
    return p.last ? 2 : 1;
  };
  return shuffle(questions, random).sort((a, b) => rank(a) - rank(b));
}

/**
 * クイック10問の対象になる問題。
 * pool: { unanswered: 未回答, wrong: 前回まちがえた, checked: チェックした } のうち true のものを合わせる。
 */
export function quickPool(questions, progress, checks, pool) {
  return questions.filter((q) => {
    const p = progress[q.id];
    return (pool.unanswered && !p) || (pool.wrong && p && p.last === false) || (pool.checked && Boolean(checks[q.id]));
  });
}

// シナリオのある試験の模試で、出すシナリオの数（CCAR-F の試験ガイド：6つから4つを無作為に選ぶ）
export const MOCK_SCENARIOS = 4;
// シナリオのある試験の模試で許す、分野の配分のずれ（配分に足りない問題の数）。
// 1シナリオの問題数をそろえると、配分どおりにできる組み合わせが少ないので、少しのずれは許す
export const MOCK_DOMAIN_GAP = 3;

/** シナリオのある試験の模試で、1つのシナリオから出す問題の数。シナリオのない試験では null */
export function mockPerScenario(exam) {
  if (!exam.scenarios) return null;
  return Math.floor(exam.domains.reduce((n, d) => n + d.mock_items, 0) / MOCK_SCENARIOS);
}

/** 分野ごとの出題数（mock_items）に足りない問題の数の合計 */
function domainGap(exam, picked) {
  return exam.domains.reduce((n, d) => n + Math.max(0, d.mock_items - picked.filter((q) => q.domain === d.id).length), 0);
}

/**
 * 決めたシナリオから同じ数ずつ選び、分野の配分に近づける。返り値はシナリオごとの問題の配列。
 * まず無作為に選び、多すぎる分野の問題を、同じシナリオの足りない分野の問題と入れ替えていく。
 * 1回で入れ替えられないときは、ほかの分野を間にはさむ（分野を点、入れ替えを矢印とみて、最短の道を探す）。
 */
function pickFromScenarios(exam, questions, scenarioIds, per, random) {
  const blocks = scenarioIds.map((id) => {
    const pool = shuffle(questions.filter((q) => q.scenario === id), random);
    return { used: pool.slice(0, per), rest: pool.slice(per) };
  });
  const surplus = (d) => blocks.reduce((n, b) => n + b.used.filter((q) => q.domain === d.id).length, 0) - d.mock_items;
  /** 分野 from の問題を1つ外し、同じシナリオの分野 to の問題を1つ入れられる所。なければ undefined */
  const swapAt = (from, to) => blocks.find((b) => b.used.some((q) => q.domain === from) && b.rest.some((q) => q.domain === to));

  for (;;) {
    const over = exam.domains.filter((d) => surplus(d) > 0).map((d) => d.id);
    const under = new Set(exam.domains.filter((d) => surplus(d) < 0).map((d) => d.id));
    const prev = new Map(over.map((id) => [id, null]));
    let goal = null;
    for (const from of prev.keys()) { // Map は、回している間に足したものも順に回る
      if (under.has(from)) {
        goal = from;
        break;
      }
      for (const d of exam.domains) if (!prev.has(d.id) && swapAt(from, d.id)) prev.set(d.id, from);
    }
    if (!goal) return blocks.map((b) => b.used);
    for (let to = goal; prev.get(to); to = prev.get(to)) {
      const from = prev.get(to);
      const b = swapAt(from, to);
      const i = b.used.findIndex((q) => q.domain === from);
      const j = b.rest.findIndex((q) => q.domain === to);
      [b.used[i], b.rest[j]] = [b.rest[j], b.used[i]];
    }
  }
}

/** items から n 個を選ぶ組み合わせのすべて */
function combinations(items, n) {
  if (n === 0) return [[]];
  return items.flatMap((x, i) => combinations(items.slice(i + 1), n - 1).map((rest) => [x, ...rest]));
}

/**
 * シナリオのある試験の模試。シナリオを無作為に4つ選び、同じ数ずつ、シナリオごとにまとめて並べる。
 * 分野の配分から大きく外れる組み合わせ（ずれが MOCK_DOMAIN_GAP を超えるもの）は使わない。
 * どの組み合わせも外れるとき（問題が少ないとき）は、いちばん近いものにする。
 */
function pickScenarioMock(exam, questions, random) {
  const per = mockPerScenario(exam);
  let best = null;
  for (const ids of shuffle(combinations(exam.scenarios.map((s) => s.id), MOCK_SCENARIOS), random)) {
    const blocks = pickFromScenarios(exam, questions, ids, per, random);
    const gap = domainGap(exam, blocks.flat());
    if (!best || gap < best.gap) best = { blocks, gap };
    if (gap <= MOCK_DOMAIN_GAP) break;
  }
  return shuffle(best.blocks, random).flatMap((b) => shuffle(b, random));
}

/**
 * 模試の問題を選ぶ。シナリオのない試験では、分野ごとの出題数（mock_items）どおりに選んで混ぜる。
 * シナリオのある試験では、シナリオごとにまとめる（pickScenarioMock）。問題が足りないときはある分だけ。
 */
export function pickMock(exam, questions, random = Math.random) {
  if (exam.scenarios) return pickScenarioMock(exam, questions, random);
  const picked = [];
  for (const d of exam.domains) {
    const pool = shuffle(questions.filter((q) => q.domain === d.id), random);
    picked.push(...pool.slice(0, d.mock_items));
  }
  return shuffle(picked, random);
}

/**
 * 出題する問題を選ぶ。
 * options: { mode, domain, count, checks, pool }
 *   quick：pool に当てはまる問題からランダムに count 問
 *   drill：その分野の全問（未回答 → 前回まちがい → 前回正解 の順）
 *   mock ：本番の形（分野の配分どおり。シナリオのある試験は、シナリオ4つを同じ数ずつ）
 */
export function pickQuestions(exam, questions, progress, { mode, domain = null, count = 10, checks = {}, pool = {} }, random = Math.random) {
  switch (mode) {
    case "quick":
      return shuffle(quickPool(questions, progress, checks, pool), random).slice(0, count);
    case "drill":
      return prioritize(questions.filter((q) => q.domain === domain), progress, random);
    case "mock":
      return pickMock(exam, questions, random);
    default:
      throw new Error(`不明なモード: ${mode}`);
  }
}

/** 新しいセッション（解いている途中の状態）を作る。選択肢の並び順もここで決めて保存する。 */
export function createSession(exam, picked, { mode, domain = null, shuffleOptions = true }, now = Date.now(), random = Math.random) {
  const order = {};
  for (const q of picked) {
    const ids = q.en.options.map((o) => o.id);
    order[q.id] = shuffleOptions ? shuffle(ids, random) : ids;
  }
  return {
    v: 2,
    exam: exam.id,
    mode,
    domain,
    ids: picked.map((q) => q.id),
    order,
    index: 0,
    sel: {}, // 選んでいる選択肢 { [id]: [...] }。採点していなくても残す
    graded: {}, // 採点した問題 { [id]: { correct, prev } }。prev は採点前の学習記録（取り消し用）
    checks: {}, // 模試の間だけのチェック { [id]: true }。練習ではチェックを直接保存する
    startedAt: now,
    deadline: mode === "mock" ? now + exam.exam.minutes * 60 * 1000 : null,
  };
}

/** アプリが出題できる問題の型（docs/data-format.md）。ほかの型の問題は、アプリが古いときのために出題しない */
export const QUESTION_TYPES = new Set(["single", "multi", "dropdown"]);

/**
 * 選んだ数。選択肢の問題は選んだ選択肢の配列、ドロップダウンの問題は { 行の id: 答えの id } で持つので、
 * どちらでも数えられるようにする（ドロップダウンは答えた行の数）。
 */
export function selectionCount(selected) {
  if (Array.isArray(selected)) return selected.length;
  return selected ? Object.keys(selected).length : 0;
}

/** ドロップダウンの問題で選んだ答え（{ 行の id: 答えの id }）。選択肢の配列などが来たら空にする */
export function rowAnswers(selected) {
  return selected && !Array.isArray(selected) && typeof selected === "object" ? selected : {};
}

/**
 * 選んだ選択肢が正解か。複数選択は、正解の組み合わせと完全に一致したときだけ正解。
 * ドロップダウンの問題は、すべての行が合ったときだけ正解（docs/data-format.md「2-5」）。
 */
export function isCorrect(question, selected) {
  if (question.type === "dropdown") {
    const s = rowAnswers(selected);
    return Object.entries(question.answer).every(([row, a]) => s[row] === a);
  }
  if (!Array.isArray(selected)) return false;
  const a = [...question.answer].sort();
  const s = [...new Set(selected)].sort();
  return a.length === s.length && a.every((x, i) => x === s[i]);
}

/** 問題番号のボタンに出す状態："correct" / "wrong"（採点済み）、"draft"（選んだが未採点）、"none" */
export function questionState(session, id) {
  const g = session.graded[id];
  if (g) return g.correct ? "correct" : "wrong";
  return selectionCount(session.sel[id]) ? "draft" : "none";
}

/**
 * セッションの結果をまとめる。採点していない問題は未回答（不正解として数える）。
 * checks：結果に出すチェックの状態 { [id]: true }
 */
export function summarize(session, exam, byId, checks = {}) {
  const domains = new Map(exam.domains.map((d) => [d.id, { id: d.id, name: d.name, correct: 0, total: 0 }]));
  let correct = 0;
  const items = [];
  for (const id of session.ids) {
    const q = byId.get(id);
    if (!q) continue;
    const g = session.graded[id];
    const ok = Boolean(g && g.correct);
    if (ok) correct += 1;
    const d = domains.get(q.domain);
    if (d) {
      d.total += 1;
      if (ok) d.correct += 1;
    }
    items.push({ id, domain: q.domain, answered: Boolean(g), correct: ok, selected: g ? session.sel[id] || [] : [], checked: Boolean(checks[id]) });
  }
  const total = items.length;
  const rate = total ? correct / total : 0;
  return {
    exam: session.exam,
    mode: session.mode,
    domain: session.domain,
    lang: session.lang, // 解いていたときの言語。結果画面の問題もこの言語で出す
    correct,
    total,
    rate,
    passEstimate: exam.exam.pass_raw_estimate,
    passed: session.mode === "mock" ? rate >= exam.exam.pass_raw_estimate : null,
    byDomain: [...domains.values()].filter((d) => d.total > 0),
    items,
    startedAt: session.startedAt,
    finishedAt: Date.now(),
  };
}

/** 試験全体と分野ごとの学習状況（問題数・回答済み）と、クイック10問の対象の数 */
export function overallStats(exam, questions, progress, checks = {}) {
  const rows = exam.domains.map((d) => ({ id: d.id, name: d.name, total: 0, seen: 0 }));
  const byId = new Map(rows.map((r) => [r.id, r]));
  let wrong = 0;
  let checked = 0;
  for (const q of questions) {
    const r = byId.get(q.domain);
    if (!r) continue;
    r.total += 1;
    const p = progress[q.id];
    if (p) {
      r.seen += 1;
      if (p.last === false) wrong += 1;
    }
    if (checks[q.id]) checked += 1;
  }
  const total = rows.reduce((n, r) => n + r.total, 0);
  const seen = rows.reduce((n, r) => n + r.seen, 0);
  return { rows, total, seen, unanswered: total - seen, wrong, checked };
}
