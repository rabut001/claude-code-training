// 問題データの読み込み（build.py が生成した app/data/ を読む）

import { QUESTION_TYPES } from "./quiz.js";
import { todayIso } from "./util.js";

let indexCache = null;
const examCache = new Map();

async function fetchJson(path) {
  const res = await fetch(path, { cache: "no-cache" });
  if (!res.ok) throw new Error(`${path} を読み込めませんでした（${res.status}）`);
  return res.json();
}

// 試験の区分（コードの「-」の前）と段階（後ろ）の並び順。ここにない区分・段階は後ろに、コード順で並ぶ
const FAMILY_ORDER = ["CCAO", "CCDV", "CCAR"];
const LEVEL_ORDER = ["F", "P"];

/**
 * 試験の並び順（ホームと設定の一覧）。次の順に比べる。
 *   1. いま受けられる版か（edition.until を過ぎていない版が先。まだ始まっていない版も「受けられる」側）
 *   2. 区分：CCAO → CCDV → CCAR
 *   3. 段階：F（Foundations）→ P（Professional）
 *   4. 版の開始日（edition.from）の新しい順。開始日のない版（最初の版）は後ろ
 */
export function compareExams(a, b, today = todayIso()) {
  const rank = (list, v) => (list.includes(v) ? list.indexOf(v) : list.length);
  const key = (e) => {
    const [family = "", level = ""] = e.code.split("-");
    const { from = null, until = null } = e.edition || {};
    return { expired: until && today > until ? 1 : 0, family, level, from: from || "" };
  };
  const x = key(a);
  const y = key(b);
  return (
    x.expired - y.expired ||
    rank(FAMILY_ORDER, x.family) - rank(FAMILY_ORDER, y.family) ||
    x.family.localeCompare(y.family) ||
    rank(LEVEL_ORDER, x.level) - rank(LEVEL_ORDER, y.level) ||
    x.level.localeCompare(y.level) ||
    y.from.localeCompare(x.from) ||
    a.id.localeCompare(b.id)
  );
}

/** 試験の一覧。並び順は compareExams */
export async function loadIndex() {
  if (!indexCache) {
    const index = await fetchJson("data/index.json");
    index.exams.sort((a, b) => compareExams(a, b));
    indexCache = index;
  }
  return indexCache;
}

/** 試験1つ分（試験情報と全問題）。問題は id で引けるようにしておく。 */
export async function loadExam(examId) {
  if (!examCache.has(examId)) {
    const index = await loadIndex();
    const entry = index.exams.find((e) => e.id === examId);
    if (!entry) throw new Error(`試験 ${examId} が見つかりません`);
    const bundle = await fetchJson(`data/${entry.file}`);
    // このアプリが知らない型の問題（データだけ新しくなったとき）は出題しない
    bundle.questions = bundle.questions.filter((q) => QUESTION_TYPES.has(q.type));
    const byId = new Map(bundle.questions.map((q) => [q.id, q]));
    const domains = new Map(bundle.exam.domains.map((d) => [d.id, d]));
    examCache.set(examId, { ...bundle, byId, domains });
  }
  return examCache.get(examId);
}

export async function loadNotice() {
  const index = await loadIndex();
  const res = await fetch(`data/${index.notice}`, { cache: "no-cache" });
  if (!res.ok) throw new Error("NOTICE.md を読み込めませんでした");
  return res.text();
}

/** 和訳を出してよい状態（docs/data-format.md「2-2」）。draft は確認前なので英語で出す */
const PUBLISHED = new Set(["checked", "reviewed"]);

export function isTranslated(question) {
  return Boolean(question.ja) && PUBLISHED.has(question.ja.status);
}

/**
 * 表示する言語の文面を返す。和訳がない問題は英語にする。
 * 返り値の lang は実際に表示する言語、fallback は「日本語を希望したが未訳だった」か。
 */
export function textOf(question, wantLang) {
  const useJa = wantLang === "ja" && isTranslated(question);
  const t = useJa ? question.ja : question.en;
  return {
    lang: useJa ? "ja" : "en",
    fallback: wantLang === "ja" && !useJa,
    question: t.question,
    choices: t.choices || [],
    options: t.options,
    explanation: t.explanation,
  };
}
