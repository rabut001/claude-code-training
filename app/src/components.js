// 複数の画面で使う部品
//
// 部品の使い分け（どれが押せるかを見た目で分ける）
//   白い角丸の箱（card）……… 押すと別の画面へ移る。右端に › を付ける
//   ボタン（btn）…………… その場で操作する。塗りつぶし（btn--primary）は画面に1つまで
//   チェックボックス（tick）… オン・オフする。色は付けず、黒の ✔ で示す
//   選択肢（option）………… 白い箱。採点後は押せないので、箱をやめて色だけにする
//   シナリオ（scenario）…… 枠なし。見出しの行を押すと、説明を開閉する（右端の › が回る）
//   枠なし ……………………… 表示するだけのもの
// 色の使い分け
//   青（accent）＝選んでいるもの・いまの問題・主な操作、緑（ok）＝正解、赤（ng）＝不正解・注意・削除、それ以外は黒と灰

import { el, richText, todayIso } from "./util.js";
import { textOf } from "./data.js";
import { rowAnswers } from "./quiz.js";

export function domainLabel(exam, domainId) {
  const d = exam.domains.get ? exam.domains.get(domainId) : exam.exam.domains.find((x) => x.id === domainId);
  return d ? d.name.ja : domainId;
}

/** セッションの名前（上部バーや「続きから」に出す）。分野別ドリルは分野名 */
export function sessionLabel(exam, session) {
  if (session.mode === "drill" && session.domain) return domainLabel(exam, session.domain);
  return { quick: "クイック10問", mock: "本番形式の模試" }[session.mode] || "";
}

// ---- 試験ガイドの版（data/exams/<exam>.json の edition。docs/data-format.md「4-1」） ----
// 試験ガイドの版が違えば別の試験として扱うので、試験名には対応する期間を添える。

/** "2026-12-06" → "2026/12/06" */
function slashDate(iso) {
  return iso.replaceAll("-", "/");
}

/** "2026-12-06" → "2026-12-07" */
function nextDay(iso) {
  const [y, m, d] = iso.split("-").map(Number);
  return new Date(Date.UTC(y, m - 1, d + 1)).toISOString().slice(0, 10);
}

// todayIso は util.js にある（data.js の並び順でも使うため）。ここからも使えるように出しておく
export { todayIso };

/** 対応する期間の表示。「2026/12/06 以前」「2026/12/07 以降」。期間が決まっていなければ "" */
export function editionLabel(edition) {
  const { from = null, until = null } = edition || {};
  if (from && until) return `${slashDate(from)}〜${slashDate(until)}`;
  if (until) return `${slashDate(until)} 以前`;
  if (from) return `${slashDate(from)} 以降`;
  return "";
}

/** 試験の名前。「CCDV-F（2026/12/06 以前）」。index.json の試験・試験情報のどちらも渡せる */
export function examTitle(exam) {
  const label = editionLabel(exam.edition);
  return label ? `${exam.code}（${label}）` : exam.code;
}

/**
 * 版の状態の印。旧版は「旧版」（赤）、いま受けられる版は「現行版」（緑）、まだ始まっていない版は null。
 * 旧版を目立たせすぎず、現行版に先に目が行くように、日付の横に小さく添える
 */
export function editionBadge(edition, today = todayIso()) {
  const { from = null, until = null } = edition || {};
  if (until && today > until) return { text: "旧版", tone: "ng" };
  if (from && today < from) return null;
  return { text: "現行版", tone: "ok" };
}

/**
 * 版の情報をいつ確かめたか（index.json の editions_checked。docs/data-format.md「4-3」）。
 * 「現行版・旧版は 2026/12/10 時点の情報です」。日付がなければ null
 */
export function editionCheckedText(checked) {
  return checked ? `現行版・旧版は ${slashDate(checked)} 時点の情報です` : null;
}

/** 「2026/12/07 以降の試験向け（現行版）」の行。期間も印もなければ null。className は行の class */
export function editionLine(edition, className, today = todayIso()) {
  const label = editionLabel(edition);
  const badge = editionBadge(edition, today);
  if (!label && !badge) return null;
  const mark = badge ? el("span", { class: `edition-badge edition-badge--${badge.tone}`, text: label ? `（${badge.text}）` : badge.text }) : null;
  return el("p", { class: className }, label ? `${label}の試験向け` : null, mark);
}

/**
 * 試験ガイドの版についての注意。注意がなければ null。
 *   short：ホームの試験カードに出す1行、long：試験のトップに出す文
 */
export function editionNotice(edition, today = todayIso()) {
  const { from = null, until = null } = edition || {};
  if (until && today > until) {
    return {
      state: "outdated",
      short: "旧版：いまの試験とは範囲が異なります",
      long: `この問題集は ${slashDate(until)} 以前の試験ガイドに基づく旧版です。いまの試験とは、出題範囲などが異なります。`,
    };
  }
  if (from && today < from) {
    return {
      state: "upcoming",
      short: `${slashDate(from)} 以降の試験向けです`,
      long: `この問題集は ${slashDate(from)} 以降に受験する試験向けです。それより前に受験する場合は、出題範囲・分野の配分・問題数が異なります。`,
    };
  }
  if (until) {
    const next = slashDate(nextDay(until));
    return {
      state: "changing",
      short: `${next} から試験の範囲が変わります`,
      long: `この問題集は ${slashDate(until)} 以前の試験ガイドに基づいています。${next} 以降に受験する場合は、出題範囲・分野の配分・問題数が変わるため、公式の試験ガイドを確認してください。`,
    };
  }
  return null;
}

/** 「180問 (回答済: 59問)」 */
export function countText(total, seen) {
  return `${total}問 (回答済: ${seen}問)`;
}

/**
 * 押すと別の画面へ移る箱。href を渡すとリンク、onClick を渡すとボタンになる。
 * body には中身（文字列・要素・配列）を渡す。
 */
export function card({ href = null, onClick = null, className = "", label = null }, ...body) {
  const props = { class: `card ${className}`.trim(), "aria-label": label };
  const chev = el("span", { class: "card__chev", "aria-hidden": "true" }, "›");
  const inner = el("div", { class: "card__body" }, ...body);
  return href ? el("a", { ...props, href }, inner, chev) : el("button", { ...props, type: "button", onclick: onClick }, inner, chev);
}

/** チェックボックスの四角（オンなら黒の ✔） */
export function tick(on) {
  return el("span", { class: "tick", "aria-hidden": "true" }, on ? "✔" : "");
}

// 問題の中に出す決まり文句。問題文を英語で表示しているときは英語にする（英語の練習中に日本語が混ざらないように）
const CARD_TEXT = {
  ja: {
    scenario: "シナリオ",
    need: (n) => `選択肢から${n}つ選ぶ`,
    explanation: "解説",
    references: "参考資料",
    options: "選択肢",
    rows: "行",
    rowLabel: (n) => `行${n}の答え`,
    placeholder: "選択",
    you: "あなたの回答",
    youRow: (text) => `あなたの回答：${text}`,
    unanswered: "未回答",
    right: (text) => `正解：${text}`,
  },
  en: {
    scenario: "Scenario",
    need: (n) => `Select ${n} options`,
    explanation: "Explanation",
    references: "References",
    options: "Options",
    rows: "Rows",
    rowLabel: (n) => `Answer for row ${n}`,
    placeholder: "Select",
    you: "Your answer",
    youRow: (text) => `Your answer: ${text}`,
    unanswered: "Not answered",
    right: (text) => `Correct: ${text}`,
  },
};

/**
 * 問題（問題文・選択肢・解説・補足）。枠では囲まず、選択肢だけを白い箱にする。
 * opts:
 *   lang        表示したい言語（"ja" / "en"）
 *   order       選択肢の並び順（id の配列）
 *   selected    選んでいる選択肢の id の配列
 *   reveal      正解と解説を表示するか
 *   onToggle    選択肢を押したときに呼ぶ（id を渡す）。null なら押せない
 *   scenarioOpen     シナリオの説明を開いておくか
 *   onScenarioToggle シナリオの説明を開閉したときに呼ぶ（開いたか true / false を渡す）
 *   onChoose    ドロップダウンの問題で、行の答えを選んだときに呼ぶ（行の id、答えの id を渡す。空に戻したら ""）。null なら選べない
 * ドロップダウンの問題（type: dropdown）では、選択肢（options）が行になり、selected は { 行の id: 答えの id }
 */
export function questionCard(exam, q, { lang, order, selected = [], reveal = false, onToggle = null, onChoose = null, scenarioOpen = true, onScenarioToggle = null }) {
  const t = textOf(q, lang);
  const L = CARD_TEXT[t.lang];
  const ids = order && order.length ? order : t.options.map((o) => o.id);
  const dropdown = q.type === "dropdown";
  const list = dropdown
    ? dropdownRows(q, t, L, ids, rowAnswers(selected), reveal, onChoose)
    : optionList(q, t, L, ids, Array.isArray(selected) ? selected : [], reveal, onToggle);
  // 複数選ぶ問題だけ、選ぶ数を添える（ドロップダウンの問題は、問題文の最後に選び方が書いてある）
  const need = q.type === "multi" ? L.need(q.select) : null;

  let explanation = null;
  if (reveal) {
    const refs = q.references && q.references.length
      ? el(
          "ul",
          { class: "refs" },
          q.references.map((r) => el("li", {}, el("a", { href: r.url, target: "_blank", rel: "noopener" }, r.title))),
        )
      : null;
    explanation = t.explanation || refs
      ? el("section", { class: "explain" }, el("h3", { text: L.explanation }), t.explanation ? el("p", {}, richText(t.explanation)) : null, refs ? el("h3", { text: L.references }) : null, refs)
      : null;
  }

  // このアプリの作成者による補足（元の問題集の文章とは区別して表示する）。表示中の言語に合わせる
  let supplement = null;
  if (reveal && q.supplement) {
    const supLang = t.lang === "en" && q.supplement.en ? "en" : "ja";
    const body = q.supplement[supLang];
    if (body) {
      supplement = el(
        "aside",
        { class: "supplement", lang: supLang },
        el("h3", { text: supLang === "en" ? "Supplement (added by the author of this app)" : "補足（このアプリの作成者による追記）" }),
        el("p", {}, richText(resolveOptionRefs(body, ids, { numbered: dropdown, lang: supLang }))),
      );
    }
  }

  return el(
    "article",
    { class: "qcard", lang: t.lang },
    t.fallback ? el("p", { class: "qnote", lang: "ja", text: "未訳のため英語で表示しています" }) : null,
    scenarioBlock(exam, q, t.lang, L, scenarioOpen, onScenarioToggle),
    el("p", { class: "qtext" }, richText(t.question)),
    need ? el("p", { class: "qneed", text: need }) : null,
    list,
    explanation,
    supplement,
  );
}

/**
 * 問題が属するシナリオの名前と説明（docs/data-format.md「4-2」）。シナリオのない試験では null。
 * 同じシナリオの問題が続くので、説明はたためるようにする
 */
function scenarioBlock(exam, q, lang, L, open, onToggle) {
  const sc = (exam.exam.scenarios || []).find((s) => s.id === q.scenario);
  if (!sc) return null;
  return el(
    "details",
    { class: "scenario", open, ontoggle: onToggle ? (e) => onToggle(e.target.open) : null },
    el(
      "summary",
      {},
      el("span", { class: "scenario__label", text: L.scenario }),
      el("span", { class: "scenario__name", text: sc.name[lang] }),
      el("span", { class: "scenario__chev", "aria-hidden": "true", text: "›" }),
    ),
    el("p", { class: "scenario__text", text: sc.description[lang] }),
  );
}

/** 選択肢の問題（single・multi）の選択肢。押して選ぶ */
function optionList(q, t, L, ids, selected, reveal, onToggle) {
  const optById = new Map(t.options.map((o) => [o.id, o]));
  const multi = q.type === "multi";
  const chosen = new Set(selected);
  const answer = new Set(q.answer);

  const list = el("div", { class: "options", role: multi ? "group" : "radiogroup", "aria-label": L.options });
  ids.forEach((id, i) => {
    const o = optById.get(id);
    if (!o) return;
    const isChosen = chosen.has(id);
    const isAnswer = answer.has(id);
    let cls = "option";
    if (reveal) {
      cls += " is-rev";
      if (isAnswer) cls += " is-correct";
      else if (isChosen) cls += " is-wrong";
    } else if (isChosen) {
      cls += " is-chosen";
    }
    const mark = reveal ? (isAnswer ? "✓" : isChosen ? "✗" : "") : "";
    const btn = el(
      "button",
      {
        type: "button",
        class: cls,
        role: multi ? "checkbox" : "radio",
        "aria-checked": isChosen ? "true" : "false",
        disabled: !onToggle,
        onclick: onToggle ? () => onToggle(id) : null,
      },
      el("span", { class: "option__key", "aria-hidden": "true" }, mark || String.fromCharCode(65 + i)),
      el(
        "span",
        { class: "option__text" },
        richText(o.text),
        reveal && isChosen ? el("span", { class: "option__you", text: L.you }) : null,
      ),
    );
    const note = reveal && o.note ? el("p", { class: "option__note" }, richText(o.note)) : null;
    list.append(el("div", { class: "option-wrap" }, btn, note));
  });
  return list;
}

// ドロップダウンを文の横に置く、答えの名前の幅の上限（半角を1、全角を2として数える。"選択"・"Select" と同じくらいまで）
const SIDE_CHOICE_WIDTH = 6;

/** 文字列の見た目の幅（半角を1、全角を2として数える） */
function textWidth(text) {
  let n = 0;
  for (const ch of String(text)) n += ch.charCodeAt(0) > 0xff ? 2 : 1;
  return n;
}

/**
 * ドロップダウンの問題（docs/data-format.md「2-5」）の行。行には 1, 2, … と番号を振り、
 * 行ごとに答えの一覧（choices）からドロップダウンで選ぶ。答えの一覧の並び順は入れ替えない。
 * 答え合わせでは、行ごとに ✓／✗ と正しい答えを出す（採点は、すべての行が合ったときだけ正解）。
 */
function dropdownRows(q, t, L, ids, selected, reveal, onChoose) {
  const rowById = new Map(t.options.map((o) => [o.id, o]));
  const choiceText = new Map(t.choices.map((c) => [c.id, c.text]));
  // 答えの名前が短ければ（Yes・No など）、ドロップダウンを文の横に置いて行を低くする。
  // 長いときは横に置くと文の幅が狭くなってかえって高くなるので、文の下に置く
  const side = Math.max(...t.choices.map((c) => textWidth(c.text))) <= SIDE_CHOICE_WIDTH;
  const list = el("div", { class: `rows${side ? " rows--side" : ""}`, role: "group", "aria-label": L.rows });
  ids.forEach((id, i) => {
    const row = rowById.get(id);
    if (!row) return;
    const mine = selected[id] || "";
    const right = q.answer[id];
    const ok = mine === right;
    let control;
    if (reveal) {
      control = el(
        "p",
        { class: "row__result" },
        el("span", { class: "row__you" }, L.youRow(mine ? choiceText.get(mine) || mine : L.unanswered)),
        ok ? null : el("span", { class: "row__right" }, L.right(choiceText.get(right) || right)),
      );
    } else {
      const select = el(
        "select",
        {
          class: `row__select${mine ? " is-chosen" : ""}`,
          "aria-label": L.rowLabel(i + 1),
          disabled: !onChoose,
          onchange: onChoose ? (e) => onChoose(id, e.target.value) : null,
        },
        el("option", { value: "", text: L.placeholder }),
        t.choices.map((c) => el("option", { value: c.id, text: c.text })),
      );
      select.value = mine;
      control = select;
    }
    let cls = "row";
    if (reveal) cls += ok ? " is-correct" : " is-wrong";
    const mark = reveal ? (ok ? "✓" : "✗") : String(i + 1);
    const note = reveal && row.note ? el("p", { class: "option__note" }, richText(row.note)) : null;
    list.append(
      el(
        "div",
        { class: "option-wrap" },
        el(
          "div",
          { class: cls },
          el("span", { class: "option__key", "aria-hidden": "true" }, mark),
          el("div", { class: "row__body" }, el("p", { class: "row__text" }, richText(row.text)), control),
        ),
        note,
      ),
    );
  });
  return list;
}

/**
 * 補足の中の {a}・{b} などを、画面に出ている選択肢の記号（A, B, …）に置き換える。
 * 選択肢は並び順を入れ替えて表示するので、id ではなく表示した位置で記号が決まる。
 * ドロップダウンの問題（numbered）では、行の番号（「行1」、英語では "row 1"）に置き換える。
 */
export function resolveOptionRefs(text, displayedIds, { numbered = false, lang = "ja" } = {}) {
  return String(text).replace(/\{([a-z])\}/g, (whole, id) => {
    const i = displayedIds.indexOf(id);
    if (i < 0) return whole;
    if (numbered) return lang === "en" ? `row ${i + 1}` : `行${i + 1}`;
    return String.fromCharCode(65 + i);
  });
}

export function emptyState(title, body, action = null) {
  return el("div", { class: "empty" }, el("p", { class: "empty__title", text: title }), body ? el("p", { text: body }) : null, action);
}
