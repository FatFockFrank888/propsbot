/**
 * Propsbot – Google-arket.
 *
 * Installeras en gång: Tillägg → Apps Script → markera allt i filen och ersätt med hela den här filen → Spara →
 * välj byggArket och tryck Kör. Därefter finns menyn "Propsbot" i arket.
 *
 * Arkets uppbyggnad (allt uppdateras av sig självt via IMPORTDATA från botens webbsida):
 *   Översikt      – nyckeltalskort för det vi spelar (A + B Tier), tabeller per nivå och sport, resultatkurva
 *   📊 Statistik   – kurvor och uppdelningar: marknad, odds, edge, insats, sport, sida, bolag, vecka
 *   ⚽ Fotboll     – nyckeltal för sporten · öppna A/B-spel · senaste avgjorda · alla bokföringar · alla spel
 *   🏀 NBA         – samma
 *   🚩 Hörnspel    – egen bokföring för hörnmarknaderna (annars inbakade i ⚽ Fotboll): nyckeltal, nivåfördelning,
 *                    öppna/avgjorda och alla hörnspel. Testspår (bokforing_hornor_test.json) + ev. tier-graderade.
 *   🎰 Parlayer    – 2–4-bens värde-parlayer av redan godkända A/B NBA-spel (propsbot/parlays.py), 28/11.
 *   🛑 Spärrar     – varje spärr utvärderad på sina skuggspel: ROI, CLV och slagen stängning (15/12)
 *   Parametrar    – alla regler per sport (samma som webbsidans flik)
 *   _data_*       – dolda rådataflikar (IMPORTDATA). Rör inte.
 * Gamla flikar raderas inte: de döps om till "arkiv – <namn>" och döljs.
 */

const BASE = "https://fatfockfrank888.github.io/propsbot/csv/";
const SPORTS = [
  {key: "fotboll", name: "Fotboll", tab: "⚽ Fotboll"},
  {key: "nba", name: "NBA", tab: "🏀 NBA"},
];
const STATS_TAB = "📊 Statistik";
const RAW = {sammanfattning: "_data_sammanfattning", fotboll: "_data_fotboll", nba: "_data_nba",
             parametrar: "_data_parametrar", tier_nyckeltal: "_data_tier_nyckeltal", tier_stats: "_data_tier_stats",
             tier_kurva: "_data_tier_kurva", tier_vecka: "_data_tier_vecka", spelarprops: "_data_spelarprops",
             parlayer: "_data_parlayer", sparrar: "_data_sparrar"};
const SP_TAB = "🧪 Spelarprops";
const HORN_TAB = "🚩 Hörnspel";
const PARLAY_TAB = "🎰 Parlayer";
const SPARR_TAB = "🛑 Spärrar";
const OWN = ["Översikt", STATS_TAB, "Parametrar"].concat(SPORTS.map(s => s.tab)).concat([HORN_TAB, SP_TAB, PARLAY_TAB, SPARR_TAB])
  .concat(Object.values(RAW));

// ------------------------------------------------------------------ utseende
// 15/12: mörkt tema E · Kupongen mörk, samma färger som webbappen.
const FONT = "Roboto";
const BG = "#111a2b", INK = "#eaf0f8", MUTED = "#9aa8bc", LINE = "#26324a", CARD = "#1b2539", HEAD = "#172133",
      BANNER = "#0d1422", HEAD_INK = "#c8d2e0", GRID = "#26324a", BASE_LINE = "#3a4862";
const POS = "#3fcb94", NEG = "#f0616d", OPEN = "#6ab2f2";
// Nivåernas färger: samma i tabeller (mörk ton) och diagram (full färg). A+B = det vi spelar.
const TIER = {
  "A+B":    {color: "#eaf0f8", tint: "#2a3650"},
  "A Tier": {color: "#ff6a2b", tint: "#4a2a1e"},
  "B Tier": {color: "#6ab2f2", tint: "#1e3450"},
  "C Tier": {color: "#3fcb94", tint: "#173a33"},
};
const NCOL = 18;   // innehållet ligger i kolumn B–S (A är marginal)
const F = {
  int: "0", u: '+0.0"u";-0.0"u";0.0"u"', u2: '+0.00"u";-0.00"u";0.00"u"', units: '0"u"',
  pct: '0.0" %"', spct: '+0.0" %";-0.0" %";0.0" %"', clv: '+0.00" %";-0.00" %";0.00" %"',
  frac: "0.0%", odds: "0.00", line: "0.0", dt: "d mmm hh:mm",
};
const TIER_NOTE = "A och B Tier spelas (notis) · C Tier är bara bokföring · flat 1–3u, 1u = 1 % av kassan";

function onOpen() {
  SpreadsheetApp.getUi().createMenu("Propsbot")
    .addItem("Uppdatera data nu", "uppdatera")
    .addItem("Bygg om arket", "byggArket")
    .addToUi();
}

function importFormula_(name) {
  // ?v= tvingar Google att hämta om filen (annars cachas IMPORTDATA i upp till en timme)
  return '=IMPORTDATA("' + BASE + name + '.csv?v=' + Date.now() + '", ",", "en_US")';
}

function uppdatera() {
  const ss = SpreadsheetApp.getActive();
  Object.entries(RAW).forEach(([file, tab]) => {
    const sh = ss.getSheetByName(tab);
    if (sh) retry_(() => sh.getRange("A1").setFormula(importFormula_(file)));
  });
  try { retry_(() => SpreadsheetApp.flush()); } catch (e) { /* Google räknar fortfarande om – datan kommer ändå */ }
  ss.toast("Data hämtad från boten.", "Propsbot", 5);
}

function byggArket() {
  const ss = SpreadsheetApp.getActive();
  // 1. Gamla flikar arkiveras (döljs, raderas aldrig).
  ss.getSheets().forEach(sh => {
    const n = sh.getName();
    if (OWN.indexOf(n) === -1 && n.indexOf("arkiv – ") !== 0) {
      let nn = "arkiv – " + n, i = 2;
      while (ss.getSheetByName(nn)) nn = "arkiv – " + n + " (" + (i++) + ")";
      sh.setName(nn);
      if (ss.getSheets().filter(x => !x.isSheetHidden()).length > 1) sh.hideSheet();
    }
  });
  // 2. Rådata
  Object.entries(RAW).forEach(([file, tab]) => {
    const sh = getOrCreate_(ss, tab);
    retry_(() => { sh.clear(); sh.getRange("A1").setFormula(importFormula_(file)); });
    sh.hideSheet();
  });
  // 3. Synliga flikar (varje flik byggs om från grunden, så ett nytt försök är ofarligt)
  retry_(() => buildOverview_(ss));
  retry_(() => buildStats_(ss));
  SPORTS.forEach(s => retry_(() => buildSport_(ss, s)));
  retry_(() => buildHornspel_(ss));
  retry_(() => buildSpelarprops_(ss));
  retry_(() => buildParlayer_(ss));
  retry_(() => buildSparrar_(ss));
  retry_(() => buildParams_(ss));
  // 4. Ordning
  const order = ["Översikt", STATS_TAB].concat(SPORTS.map(s => s.tab)).concat([HORN_TAB, SP_TAB, PARLAY_TAB, SPARR_TAB, "Parametrar"]);
  order.forEach((n, i) => { ss.setActiveSheet(ss.getSheetByName(n)); ss.moveActiveSheet(i + 1); });
  ss.setActiveSheet(ss.getSheetByName("Översikt"));
  try { SpreadsheetApp.flush(); } catch (e) { /* omräkningen fortsätter i bakgrunden */ }
  ss.toast("Arket är ombyggt. Gamla flikar ligger dolda som 'arkiv – …'.", "Propsbot", 8);
}

// ------------------------------------------------------------------ byggstenar
function getOrCreate_(ss, name) {
  return ss.getSheetByName(name) || ss.insertSheet(name);
}

function retry_(fn) {
  for (let i = 0; i < 4; i++) {
    try { return fn(); } catch (e) {
      if (i === 3) throw e;
      try { SpreadsheetApp.flush(); } catch (e2) { /* ignorera */ }
      Utilities.sleep(3000 * (i + 1));
    }
  }
}

/** Tömmer fliken helt och ger den grundutseendet: inga rutnät, ett typsnitt, marginal i kolumn A. */
function prep_(ss, name, fixedRows) {
  const sh = getOrCreate_(ss, name);
  sh.showSheet();
  sh.getRange(1, 1, sh.getMaxRows(), sh.getMaxColumns()).breakApart();
  sh.clear();
  sh.clearConditionalFormatRules();
  sh.getCharts().forEach(c => sh.removeChart(c));
  sh.getBandings().forEach(b => b.remove());
  sh.setFrozenRows(0);
  if (sh.getMaxColumns() < NCOL + 1) sh.insertColumnsAfter(sh.getMaxColumns(), NCOL + 1 - sh.getMaxColumns());
  if (fixedRows !== false) sh.setRowHeights(1, sh.getMaxRows(), 22);
  sh.setHiddenGridlines(true);
  const all = sh.getRange(1, 1, sh.getMaxRows(), sh.getMaxColumns());
  all.setFontFamily(FONT).setFontSize(10).setFontColor(INK).setVerticalAlignment("middle").setBackground(BG);
  try { sh.setTabColor(BG); } catch (e) { /* flikfärg är bara kosmetik */ }
  sh.setColumnWidth(1, 20);
  sh.setColumnWidths(2, NCOL, 96);
  return sh;
}

function banner_(sh, title, subFormula) {
  sh.setRowHeight(1, 52);
  sh.getRange(1, 1, 1, NCOL + 1).setBackground(BANNER);
  sh.getRange(1, 2).setValue(title).setFontSize(20).setFontWeight("bold").setFontColor("#ffffff");
  sh.getRange(2, 1, 1, NCOL + 1).setBackground(BANNER);
  sh.setRowHeight(2, 26);
  const sub = sh.getRange(2, 2);
  if (subFormula.charAt(0) === "=") sub.setFormula(subFormula); else sub.setValue(subFormula);
  sub.setFontColor("#cbd5e1").setFontSize(10);
  return 4;
}

/** Rubrik med tunn linje under, valfri förklaring. Returnerar raden där innehållet börjar. */
function heading_(sh, row, title, sub) {
  sh.setRowHeight(row, 30);
  sh.getRange(row, 2).setValue(title).setFontSize(14).setFontWeight("bold");
  sh.getRange(row, 2, 1, NCOL).setBorder(null, null, true, null, null, null, LINE, SpreadsheetApp.BorderStyle.SOLID);
  if (!sub) return row + 1;
  sh.getRange(row + 1, 2).setValue(sub).setFontColor(MUTED).setFontSize(9);
  return row + 2;
}

/** Nyckeltalskort: liten etikett, stort värde, grå undertext. 2 kolumner brett, 3 rader högt. */
function card_(sh, row, col, label, valueFormula, fmt, subFormula, accent) {
  const box = sh.getRange(row, col, 3, 2).setBackground(CARD);
  box.setBorder(true, true, true, true, null, null, LINE, SpreadsheetApp.BorderStyle.SOLID);
  sh.getRange(row, col, 3, 1).setBorder(null, true, null, null, null, null, accent || TIER["A+B"].color,
    SpreadsheetApp.BorderStyle.SOLID_THICK);
  sh.getRange(row, col, 1, 2).merge().setValue(label.toUpperCase()).setFontSize(8).setFontWeight("bold")
    .setFontColor(MUTED);
  const v = sh.getRange(row + 1, col, 1, 2).merge();
  v.setFormula(valueFormula).setNumberFormat(fmt).setFontSize(20).setFontWeight("bold").setHorizontalAlignment("left");
  const s = sh.getRange(row + 2, col, 1, 2).merge().setFontSize(9).setFontColor(MUTED);
  if (subFormula && subFormula.charAt(0) === "=") s.setFormula(subFormula); else s.setValue(subFormula || "");
  return v;
}

/**
 * Tabell från en QUERY: rubrikrad i ljusgrått, randiga rader, format per kolumn.
 * formats: {kolumnindex (0 = första): talformat}. Returnerar raden efter tabellens reserverade yta.
 */
function table_(sh, row, formula, ncols, nrows, formats, opts) {
  opts = opts || {};
  const need = row + nrows + 2;
  if (sh.getMaxRows() < need) sh.insertRowsAfter(sh.getMaxRows(), need - sh.getMaxRows());
  sh.getRange(row, 2).setFormula(formula);
  const head = sh.getRange(row, 2, 1, ncols);
  head.setBackground(HEAD).setFontWeight("bold").setFontColor(HEAD_INK).setFontSize(9).setWrap(true)
    .setBorder(null, null, true, null, null, null, BASE_LINE, SpreadsheetApp.BorderStyle.SOLID);
  sh.setRowHeight(row, 30);
  const body = sh.getRange(row + 1, 2, nrows, ncols);
  const band = body.applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, false, false);
  band.setFirstRowColor(BG).setSecondRowColor(CARD);
  Object.entries(formats || {}).forEach(([i, f]) => sh.getRange(row + 1, 2 + Number(i), nrows, 1).setNumberFormat(f));
  (opts.results || []).forEach(i => resultColors_(sh.getRange(row + 1, 2 + i, nrows, 1)));
  (opts.tiers || []).forEach(i => tierColors_(sh.getRange(row + 1, 2 + i, nrows, 1)));
  (opts.status || []).forEach(i => statusColors_(sh.getRange(row + 1, 2 + i, nrows, 1)));
  return row + nrows + 2;
}

function addRules_(sh, rules) {
  sh.setConditionalFormatRules(sh.getConditionalFormatRules().concat(rules));
}

function resultColors_(range) {
  const sh = range.getSheet();
  addRules_(sh, [
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(0).setFontColor(POS).setRanges([range]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberLessThan(0).setFontColor(NEG).setRanges([range]).build()]);
}

function tierColors_(range) {
  addRules_(range.getSheet(), Object.entries(TIER).map(([name, t]) =>
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo(name).setBackground(t.tint).setBold(true)
      .setRanges([range]).build()));
}

function statusColors_(range) {
  addRules_(range.getSheet(), [
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo("vunnen").setFontColor(POS).setBold(true)
      .setRanges([range]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo("förlorad").setFontColor(NEG).setRanges([range]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo("öppen").setFontColor(OPEN).setRanges([range]).build()]);
}

function q_(tab, cols, sql, empty) {
  return "=IFERROR(QUERY('" + tab + "'!" + cols + ", \"" + sql + "\", 1), \"" + (empty || "(inget än)") + "\")";
}

/** Ett värde ur tier_nyckeltal (kolumn col) för sport och nivå. Tomt eller saknas = "–". */
function nk_(sport, lvl, col) {
  const t = "'" + RAW.tier_nyckeltal + "'!";
  return "IFERROR(LET(v, INDEX(FILTER(" + t + col + ":" + col + ", " + t + "A:A=\"" + sport + "\", " + t +
    "B:B=\"" + lvl + "\"), 1), IF(v=\"\", \"–\", v)), \"–\")";
}

/** Sex kort för A + B Tier (sport = "Alla", "Fotboll" eller "NBA"). Returnerar raden efter korten. */
function kpiCards_(sh, row, sport) {
  const c = TIER["A+B"].color;
  const cards = [
    ["Resultat", "=" + nk_(sport, "A+B", "H"), F.u, '="på "&TEXT(' + nk_(sport, "A+B", "G") + ', "0.0")&"u insats"'],
    ["ROI", "=" + nk_(sport, "A+B", "I"), F.spct, "avkastning på insatsen"],
    ["Träffprocent", "=" + nk_(sport, "A+B", "F"), F.pct, '=' + nk_(sport, "A+B", "E") + '&" vunna av "&' + nk_(sport, "A+B", "D")],
    ["Snitt-CLV", "=" + nk_(sport, "A+B", "J"), F.clv, "mot stängningsoddset"],
    ["Avgjorda spel", "=" + nk_(sport, "A+B", "D"), F.int, '=' + nk_(sport, "A+B", "K") + '&" öppna just nu"'],
    ["Senaste 7 dagarna", "=" + nk_(sport, "A+B", "L"), F.u, "resultat (avspark)"],
  ];
  sh.setRowHeight(row, 20); sh.setRowHeight(row + 1, 38); sh.setRowHeight(row + 2, 20);
  cards.forEach(([label, f, fmt, sub], i) => {
    const v = card_(sh, row, 2 + i * 3, label, f, fmt, sub, c);
    if (fmt !== F.int && fmt !== F.pct) resultColors_(v);
  });
  return row + 4;
}

function nkFormats_() {
  // tabellen: Nivå, Spel, Avgjorda, Vunna, Träff, Insats, Resultat, ROI, CLV, Öppna, 7 d
  return {1: F.int, 2: F.int, 3: F.int, 4: F.pct, 5: '0.0"u"', 6: F.u, 7: F.spct, 8: F.clv, 9: F.int, 10: F.u};
}

function lineChart_(sh, row, col, width, height) {
  const src = SpreadsheetApp.getActive().getSheetByName(RAW.tier_kurva);
  const chart = sh.newChart().setChartType(Charts.ChartType.LINE)
    .addRange(src.getRange("A1:E2000"))
    .setNumHeaders(1)
    .setHiddenDimensionStrategy(Charts.ChartHiddenDimensionStrategy.SHOW_BOTH)
    .setPosition(row, col, 0, 0)
    .setOption("title", "Ackumulerat resultat (u) per nivå")
    .setOption("titleTextStyle", {color: INK, fontSize: 13, bold: true})
    .setOption("fontName", FONT)
    .setOption("width", width).setOption("height", height)
    .setOption("colors", ["A+B", "A Tier", "B Tier", "C Tier"].map(n => TIER[n].color))
    .setOption("series", {0: {lineWidth: 3}, 1: {lineWidth: 2}, 2: {lineWidth: 2}, 3: {lineWidth: 2, lineDashStyle: [4, 3]}})
    .setOption("legend", {position: "top", textStyle: {color: MUTED}})
    .setOption("hAxis", {textStyle: {color: MUTED}, gridlines: {color: "transparent"}, format: "d MMM"})
    .setOption("vAxis", {textStyle: {color: MUTED}, gridlines: {color: GRID}, baselineColor: BASE_LINE,
                         format: "+0.0;-0.0;0"})
    .setOption("chartArea", {left: 60, top: 50, width: "88%", height: "72%"})
    .setOption("backgroundColor", BG)
    .build();
  sh.insertChart(chart);
}

function weekChart_(sh, row, col, width, height) {
  const src = SpreadsheetApp.getActive().getSheetByName(RAW.tier_vecka);
  const chart = sh.newChart().setChartType(Charts.ChartType.COLUMN)
    .addRange(src.getRange("A1:D500"))
    .setNumHeaders(1)
    .setHiddenDimensionStrategy(Charts.ChartHiddenDimensionStrategy.SHOW_BOTH)
    .setPosition(row, col, 0, 0)
    .setOption("title", "Resultat (u) per vecka och nivå")
    .setOption("titleTextStyle", {color: INK, fontSize: 13, bold: true})
    .setOption("fontName", FONT)
    .setOption("width", width).setOption("height", height)
    .setOption("colors", ["A Tier", "B Tier", "C Tier"].map(n => TIER[n].color))
    .setOption("legend", {position: "top", textStyle: {color: MUTED}})
    .setOption("bar", {groupWidth: "70%"})
    .setOption("hAxis", {textStyle: {color: MUTED}, baselineColor: BASE_LINE})
    .setOption("vAxis", {textStyle: {color: MUTED}, gridlines: {color: GRID}, baselineColor: BASE_LINE,
                         format: "+0.0;-0.0;0"})
    .setOption("chartArea", {left: 60, top: 50, width: "88%", height: "70%"})
    .setOption("backgroundColor", BG)
    .build();
  sh.insertChart(chart);
}

// ------------------------------------------------------------------ Översikt
function buildOverview_(ss) {
  const sh = prep_(ss, "Översikt");
  let row = banner_(sh, "Propsbot",
    '="Uppdaterad " & IFERROR(TEXT(INDEX(\'' + RAW.sammanfattning + '\'!L:L, 2), "d mmm hh:mm") & " (UTC)", "–") & "   ·   ' +
    TIER_NOTE + '"');
  // Villkor för SportScores gratis-API (resultat för mindre ligor): länken ska synas.
  sh.getRange(2, 14).setFormula('=HYPERLINK("https://sportscore.com/", "Powered by SportScore")')
    .setFontColor("#cbd5e1").setFontSize(9).setHorizontalAlignment("right");

  row = heading_(sh, row, "Det vi spelar – A + B Tier", "Alla sporter. Gröna siffror = vinst, röda = förlust.");
  row = kpiCards_(sh, row, "Alla");

  row = heading_(sh, row, "Per nivå", "A + B = summan av det vi spelar. C Tier visar om kraven för A och B är för skarpa.");
  row = table_(sh, row, q_(RAW.tier_nyckeltal, "A:L", "select B,C,D,E,F,G,H,I,J,K,L where A='Alla' " +
    "label B 'Nivå', G 'Insats (u)', L 'Senaste 7 d'"), 11, 4, nkFormats_(), {results: [6, 7, 8, 10], tiers: [0]});

  row = heading_(sh, row, "Per sport och nivå");
  row = table_(sh, row, q_(RAW.tier_nyckeltal, "A:L", "select A,B,C,D,E,F,G,H,I,J,K,L where A is not null and A<>'Alla' limit 8 " +
    "label B 'Nivå', G 'Insats (u)', L 'Senaste 7 d'"), 12, 8,
    {2: F.int, 3: F.int, 4: F.int, 5: F.pct, 6: '0.0"u"', 7: F.u, 8: F.spct, 9: F.clv, 10: F.int, 11: F.u},
    {results: [7, 8, 9, 11], tiers: [1]});

  row = heading_(sh, row, "Utveckling", "Mer statistik i fliken " + STATS_TAB + ".");
  lineChart_(sh, row, 2, 1100, 340);
  row += 17;

  row = heading_(sh, row, "Alla bokföringar (data)",
    "A/B/C Tier = nivåerna · Live = gamla LIVE-spelen · Spel = klarar reglerna · Skugga = stoppat av en regel · " +
    "Modelltest = egna modellen · testmarknader (fouls, hörnor). Alla typer: 1u = 1 % av kassan.");
  table_(sh, row, q_(RAW.sammanfattning, "A:K", "select A,B,C,D,E,F,G,H,I,J,K"), 11, 40,
    {2: F.int, 3: F.int, 4: F.int, 5: F.pct, 6: '0.0"u"', 7: F.u, 8: F.spct, 9: F.clv, 10: F.int},
    {results: [7, 8, 9], tiers: [1]});
  sh.setColumnWidth(2, 110);
}

// ------------------------------------------------------------------ Statistik
function buildStats_(ss) {
  const sh = prep_(ss, STATS_TAB);
  let row = banner_(sh, "📊 Statistik", "A, B och C Tier uppdelat på allt som går att mäta   ·   " + TIER_NOTE);

  row = heading_(sh, row, "Resultat över tid");
  lineChart_(sh, row, 2, 1100, 340);
  row += 17;
  weekChart_(sh, row, 2, 1100, 300);
  row += 16;

  row = heading_(sh, row, "Uppdelningar",
    "Vänstra delen = A + B (det vi spelar). Till höger resultat och ROI för varje nivå var för sig. " +
    "ROI på få spel säger lite – titta på antal avgjorda.");
  const dims = [["Marknad", 20], ["Odds", 8], ["Edge", 6], ["Insats", 4], ["Sport", 3], ["Sida", 6], ["Bolag", 8],
                ["Vecka", 60]];
  const fm = {1: F.int, 2: F.int, 3: F.pct, 4: '0.0"u"', 5: F.u, 6: F.spct, 7: F.clv,
              8: F.int, 9: F.u, 10: F.spct, 11: F.int, 12: F.u, 13: F.spct, 14: F.int, 15: F.u, 16: F.spct};
  dims.forEach(([dim, n]) => {
    sh.getRange(row, 2).setValue(dim).setFontWeight("bold").setFontSize(11);
    // grupprubriker ovanför tabellen
    [["A + B Tier", 3, 7, "A+B"], ["A Tier", 10, 3, "A Tier"], ["B Tier", 13, 3, "B Tier"], ["C Tier", 16, 3, "C Tier"]]
      .forEach(([t, c, w, k]) => sh.getRange(row, c, 1, w).merge().setValue(t).setHorizontalAlignment("center")
        .setFontWeight("bold").setFontSize(9).setBackground(TIER[k].tint));
    row = table_(sh, row + 1, q_(RAW.tier_stats, "A:R",
      "select B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R where A='" + dim + "' limit " + n + " label B '" + dim + "', " +
      "C 'Spel', J 'Spel', K 'Res (u)', L 'ROI', M 'Spel', N 'Res (u)', O 'ROI', P 'Spel', Q 'Res (u)', R 'ROI'"),
      17, n, fm, {results: [5, 6, 7, 9, 10, 12, 13, 15, 16]});
  });
  sh.setColumnWidth(2, 150);
  [3, 4, 10, 13, 16].forEach(c => sh.setColumnWidth(c, 70));
}

// ------------------------------------------------------------------ Sportflikar
function buildSport_(ss, s) {
  const sh = prep_(ss, s.tab);
  const raw = RAW[s.key];
  let row = banner_(sh, s.tab, TIER_NOTE);

  row = heading_(sh, row, "Det vi spelar – A + B Tier");
  row = kpiCards_(sh, row, s.name);

  row = heading_(sh, row, "Per nivå");
  row = table_(sh, row, q_(RAW.tier_nyckeltal, "A:L", "select B,C,D,E,F,G,H,I,J,K,L where A='" + s.name + "' " +
    "label B 'Nivå', G 'Insats (u)', L 'Senaste 7 d'"), 11, 4, nkFormats_(), {results: [6, 7, 8, 10], tiers: [0]});

  row = heading_(sh, row, "Öppna A och B Tier-spel",
    "Spela till lägst oddset i notisen. Tomt = inget öppet A/B-spel just nu (du får en notis när något klarar kraven).");
  row = table_(sh, row, q_(raw, "A:S", "select C,D,E,F,G,H,I,J,K,O,P where (C='A Tier' or C='B Tier') " +
    "and Q='öppen' order by D limit 20 label C 'Tier', D 'Start', O 'Edge', P 'Insats'",
    "(inga öppna A/B Tier-spel just nu)"), 11, 20,
    {1: F.dt, 6: F.line, 8: F.odds, 9: F.frac, 10: F.units}, {tiers: [0]});

  row = heading_(sh, row, "Senaste avgjorda A, B och C Tier-spel", "De 30 senaste.");
  row = table_(sh, row, q_(raw, "A:S", "select C,D,E,F,G,H,I,K,L,M,P,Q,S where " +
    "(C='A Tier' or C='B Tier' or C='C Tier') and Q<>'öppen' order by D desc limit 30 " +
    "label C 'Tier', D 'Start', M 'CLV', P 'Insats', S 'Resultat'", "(inga avgjorda Tier-spel än)"), 13, 30,
    {1: F.dt, 6: F.line, 7: F.odds, 8: F.odds, 9: F.clv, 10: F.units, 12: F.u2},
    {tiers: [0], results: [9, 12], status: [11]});

  row = heading_(sh, row, "Alla bokföringar per typ (data)",
    "Alla typer: 1u = 1 % av kassan. Live = gamla LIVE-spelen · Spel = klarar reglerna · Skugga = stoppat av en regel.");
  row = table_(sh, row, q_(RAW.sammanfattning, "A:K", "select B,C,D,E,F,G,H,I,J,K where A='" + s.name + "' limit 16"),
    10, 16, {1: F.int, 2: F.int, 3: F.int, 4: F.pct, 5: '0.0"u"', 6: F.u, 7: F.spct, 8: F.clv, 9: F.int},
    {results: [6, 7, 8], tiers: [0]});

  row = heading_(sh, row, "Alla spel (alla typer, senaste först)", "Filtrera med Data → Skapa ett filter.");
  table_(sh, row, q_(raw, "A:S", "select A,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S order by A desc"), 18, 3000,
    {0: F.dt, 2: F.dt, 7: F.line, 9: F.odds, 10: F.odds, 11: F.clv, 12: F.frac, 13: F.frac, 17: F.u2},
    {tiers: [1], results: [11, 17], status: [15]});

  sh.setColumnWidth(2, 80);
  sh.setColumnWidth(4, 200);
  sh.setColumnWidth(5, 160);
}

// ------------------------------------------------------------------ Spelarprops (testspår)
// _data_spelarprops, A:U = CSV_COLS i propsbot/spelarprops.py: A Bokförd, B Avspark, C Match, D Spelare, E Marknad,
// F Linje, G Bolag, H Odds, I Stängning, J CLV (%), K Edge, L Sannolikhet, M Fair odds, N Hade blivit,
// O Varför inte högre, P p nuvarande, Q p brorsens, R p hybrid, S Status, T Utfall, U Resultat (u).
function buildSpelarprops_(ss) {
  const sh = prep_(ss, SP_TAB), t = "'" + RAW.spelarprops + "'!";
  let row = banner_(sh, SP_TAB, "Testspår: hybridmodellen på bekräftade startare. Ingen insats, inga notiser, ingår inte i A/B/C Tier. " +
    "Dra inga slutsatser före ~150 avgjorda spel.");
  row = heading_(sh, row, "Nyckeltal (flat 1u, struken räknas bort)");
  sh.setRowHeight(row, 20); sh.setRowHeight(row + 1, 38); sh.setRowHeight(row + 2, 20);
  const vun = "COUNTIF(" + t + "S2:S,\"vunnen\")", forl = "COUNTIF(" + t + "S2:S,\"förlorad\")", n = "(" + vun + "+" + forl + ")";
  const cards = [
    ["Spel", "=COUNTA(" + t + "C2:C)", F.int, '=COUNTIF(' + t + 'S2:S,"öppen")&" öppna"'],
    ["Avgjorda", "=" + n, F.int, '=' + vun + '&" vunna av "&' + n],
    ["Träff", '=IFERROR(' + vun + "/" + n + ',"–")', F.pct, '="väntat "&IFERROR(TEXT(AVERAGEIFS(' + t + 'L2:L,' + t + 'S2:S,"vunnen")*' + vun + '/' + n + '+AVERAGEIFS(' + t + 'L2:L,' + t + 'S2:S,"förlorad")*' + forl + '/' + n + ',"0.0%"),"–")'],
    ["ROI flat 1u", '=IFERROR((SUMIF(' + t + 'S2:S,"vunnen",' + t + 'H2:H)-' + n + ')/' + n + ',"–")', F.frac, "vinst = odds − 1"],
    ["Snitt-CLV", '=IFERROR(AVERAGEIFS(' + t + 'J2:J,' + t + 'S2:S,"<>struken",' + t + 'J2:J,"<>"),"–")', F.clv, "mot Unibets stängning"],
  ];
  cards.forEach(([label, f, fmt, sub], i) => {
    const v = card_(sh, row, 2 + i * 3, label, f, fmt, sub, TIER["C Tier"].color);
    if (fmt === F.frac || fmt === F.clv) resultColors_(v);
  });
  row += 4;
  row = heading_(sh, row, "Per nivå spelet hade fått", "Hade blivit = nivån enligt våra tier-regler (A, B, C eller – = ingen).");
  row = table_(sh, row, q_(RAW.spelarprops, "A:U", "select N, count(C), count(U), sum(U), avg(J) where N<>'' group by N order by N " +
    "label N 'Hade blivit', count(C) 'Spel', count(U) 'Avgjorda', sum(U) 'Resultat', avg(J) 'Snitt CLV'", "(inga testspel än)"), 5, 5,
    {1: F.int, 2: F.int, 3: F.u2, 4: F.clv}, {results: [3, 4]});
  row = heading_(sh, row, "Alla testspel (senast bokförda först)", "Filtrera med Data → Skapa ett filter. p = råa sannolikheter per modellvariant.");
  table_(sh, row, q_(RAW.spelarprops, "A:U", "select A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U order by A desc", "(inga testspel än)"), 21, 1000,
    {0: F.dt, 1: F.dt, 5: F.line, 7: F.odds, 8: F.odds, 9: F.clv, 10: F.frac, 11: F.frac, 12: F.odds, 15: F.frac, 16: F.frac, 17: F.frac, 20: F.u2},
    {results: [9, 20], status: [18]});
  const rng = sh.getRange(row + 1, 2 + 13, 1000, 1);
  addRules_(sh, ["A", "B", "C"].map(k => SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo(k)
    .setBackground(TIER[k + " Tier"].tint).setBold(true).setRanges([rng]).build()));
  sh.setColumnWidth(4, 200); sh.setColumnWidth(5, 140); sh.setColumnWidth(15, 220);
}

// ------------------------------------------------------------------ Parlayer (28/11)
// _data_parlayer, A:J = CSV_HEAD i propsbot/parlays.py: A Bokförd, B Antal ben, C Ben, D Kombinerad
// sannolikhet, E Kombinerat odds, F Edge (%), G Insats (kr), H Status, I Resultat (kr), J Avspark.
// Bara riktiga redan godkända A/B NBA-spel kombinerade (olika match per ben) – ingen skenläggning.
function buildParlayer_(ss) {
  const sh = prep_(ss, PARLAY_TAB), t = "'" + RAW.parlayer + "'!";
  let row = banner_(sh, PARLAY_TAB, "2–4 ben, alltid olika match (oberoende-antagande). Combo-odds antas vara " +
    "produkten av benens egna odds hos Paf – inte verifierat, kolla mot en riktig parlaykurs.");
  row = heading_(sh, row, "Nyckeltal");
  sh.setRowHeight(row, 20); sh.setRowHeight(row + 1, 38); sh.setRowHeight(row + 2, 20);
  const vun = "COUNTIF(" + t + "H2:H,\"vunnen\")", forl = "COUNTIF(" + t + "H2:H,\"förlorad\")", n = "(" + vun + "+" + forl + ")";
  const krFmt = '+0" kr";-0" kr";0" kr"';
  const cards = [
    ["Parlayer", "=COUNTA(" + t + "C2:C)", F.int, '=COUNTIF(' + t + 'H2:H,"öppen")&" öppna"'],
    ["Avgjorda", "=" + n, F.int, '=' + vun + '&" vunna av "&' + n],
    ["Träff", '=IFERROR(' + vun + "/" + n + ',"–")', F.pct, "av avgjorda parlayer"],
    ["Resultat", '=IFERROR(SUM(' + t + 'I2:I),"–")', krFmt, "summa av alla avgjorda, kr"],
  ];
  cards.forEach(([label, f, fmt, sub], i) => {
    const v = card_(sh, row, 2 + i * 3, label, f, fmt, sub, TIER["B Tier"].color);
    if (fmt === krFmt) resultColors_(v);
  });
  row += 4;
  row = heading_(sh, row, "Alla parlayer (senast bokförda först)", "Ben = alla ben i klartext med odds och bolag. Grön/röd = vunnen/förlorad.");
  table_(sh, row, q_(RAW.parlayer, "A:J", "select A,B,C,D,E,F,G,H,I,J order by A desc", "(inga parlayer än)"), 10, 500,
    {0: F.dt, 1: F.int, 3: F.frac, 4: F.odds, 5: F.pct, 6: krFmt, 8: krFmt, 9: F.dt},
    {results: [8], status: [7]});
  sh.setColumnWidth(4, 320);
}

// ------------------------------------------------------------------ Hörnspel (egen bokföring, bryts ut ur _data_fotboll)
// Samma kolumner som _data_fotboll (A:S, se buildSport_): C Typ (Hörn-test / A-C Tier), G Marknad, Q Status, S Resultat.
// Ingen egen rådatakälla – filtrerar bara G contains "Hörn" i den fotbollsdata som redan importeras.
function buildHornspel_(ss) {
  const sh = prep_(ss, HORN_TAB), t = "'" + RAW.fotboll + "'!";
  let row = banner_(sh, HORN_TAB,
    "Hörnmarknaderna (Hörnor, Hörnhandikapp, hemma-/bortalag) – egen flik, annars inbakade i ⚽ Fotboll. " +
    "Hörn-test = loggat men inte (än) graderat till Tier. " + TIER_NOTE);

  row = heading_(sh, row, "Nyckeltal (alla hörnspel, oavsett typ)");
  sh.setRowHeight(row, 20); sh.setRowHeight(row + 1, 38); sh.setRowHeight(row + 2, 20);
  const vun = "COUNTIFS(" + t + "G2:G,\"Hörn*\"," + t + "Q2:Q,\"vunnen\")",
        forl = "COUNTIFS(" + t + "G2:G,\"Hörn*\"," + t + "Q2:Q,\"förlorad\")",
        n = "(" + vun + "+" + forl + ")";
  const cards = [
    ["Spel", "=COUNTIF(" + t + "G2:G,\"Hörn*\")", F.int, '=COUNTIFS(' + t + 'G2:G,"Hörn*",' + t + 'Q2:Q,"öppen")&" öppna"'],
    ["Avgjorda", "=" + n, F.int, '=' + vun + '&" vunna av "&' + n],
    ["Träff", '=IFERROR(' + vun + "/" + n + ',"–")', F.pct, "av avgjorda hörnspel"],
    ["ROI", '=IFERROR(SUMIFS(' + t + 'S2:S,' + t + 'G2:G,"Hörn*")/SUMIFS(' + t + 'P2:P,' + t + 'G2:G,"Hörn*",' +
      t + 'Q2:Q,"<>öppen"),"–")', F.frac, "resultat / insats"],
    ["Snitt-CLV", '=IFERROR(AVERAGEIFS(' + t + 'M2:M,' + t + 'G2:G,"Hörn*",' + t + 'M2:M,"<>"),"–")', F.clv,
      "mot stängningsoddset"],
  ];
  cards.forEach(([label, f, fmt, sub], i) => {
    const v = card_(sh, row, 2 + i * 3, label, f, fmt, sub, TIER["C Tier"].color);
    if (fmt === F.frac || fmt === F.clv) resultColors_(v);
  });
  row += 4;

  row = heading_(sh, row, "Per typ", "Hörn-test = ingen insats graderad till Tier än. A/B/C Tier = spelat enligt samma regler som övrig fotboll.");
  row = table_(sh, row, q_(RAW.fotboll, "A:S",
    "select C, count(A), count(S), sum(S), avg(M) where G contains 'Hörn' group by C order by C " +
    "label C 'Typ', count(A) 'Spel', count(S) 'Avgjorda', sum(S) 'Resultat', avg(M) 'Snitt CLV'",
    "(inga hörnspel än)"), 5, 5, {1: F.int, 2: F.int, 3: F.u2, 4: F.clv}, {results: [3, 4], tiers: [0]});

  row = heading_(sh, row, "Öppna hörnspel");
  row = table_(sh, row, q_(RAW.fotboll, "A:S",
    "select C,D,E,F,G,H,I,J,K,O,P where G contains 'Hörn' and Q='öppen' order by D limit 20 " +
    "label C 'Typ', D 'Start', O 'Edge', P 'Insats'", "(inga öppna hörnspel just nu)"), 11, 20,
    {1: F.dt, 6: F.line, 8: F.odds, 9: F.frac, 10: F.units}, {tiers: [0]});

  row = heading_(sh, row, "Senaste avgjorda hörnspel", "De 30 senaste.");
  row = table_(sh, row, q_(RAW.fotboll, "A:S",
    "select C,D,E,F,G,H,I,K,L,M,P,Q,S where G contains 'Hörn' and Q<>'öppen' order by D desc limit 30 " +
    "label C 'Typ', D 'Start', M 'CLV', P 'Insats', S 'Resultat'", "(inga avgjorda hörnspel än)"), 13, 30,
    {1: F.dt, 6: F.line, 7: F.odds, 8: F.odds, 9: F.clv, 10: F.units, 12: F.u2},
    {tiers: [0], results: [9, 12], status: [11]});

  row = heading_(sh, row, "Alla hörnspel (senaste först)", "Filtrera med Data → Skapa ett filter.");
  table_(sh, row, q_(RAW.fotboll, "A:S",
    "select A,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S where G contains 'Hörn' order by A desc", "(inga hörnspel än)"),
    18, 2000, {0: F.dt, 2: F.dt, 7: F.line, 9: F.odds, 10: F.odds, 11: F.clv, 12: F.frac, 13: F.frac, 17: F.u2},
    {tiers: [1], results: [11, 17], status: [15]});

  sh.setColumnWidth(2, 80);
  sh.setColumnWidth(4, 200);
  sh.setColumnWidth(5, 160);
}

// ------------------------------------------------------------------ Parametrar
// ------------------------------------------------------------------ Spärrar (15/12)
function buildSparrar_(ss) {
  const sh = prep_(ss, SPARR_TAB);
  let row = banner_(sh, "Spärrar", "Varje spärr utvärderad på skuggspelen den stoppade. Negativ ROI = spärren skyddar pengar.");
  SPORTS.forEach(s => {
    row = heading_(sh, row, s.name, "Flat 1u per skuggspel. Slog stängning = andel där vårt odds var bättre än stängningen.");
    row = table_(sh, row, q_(RAW.sparrar, "A:K", "select B,C,D,E,F,G,H,I,J,K where A='" + s.name + "' " +
      "label H 'Resultat (u)', I 'ROI', J 'CLV', K 'Slog stängn.'"), 10, 16,
      {2: F.int, 3: F.int, 4: F.int, 5: F.int, 6: F.u, 7: F.spct, 8: F.clv, 9: F.pct}, {results: [6, 7, 8]});
  });
  sh.setColumnWidth(2, 150);
  sh.setColumnWidth(3, 300);
}

function buildParams_(ss) {
  const sh = prep_(ss, "Parametrar", false);   // radhöjd efter innehåll (långa förklaringar)
  let row = banner_(sh, "Parametrar", "Alla regler per sport – hämtas från de värden boten använder just nu.");
  ["Gemensamt"].concat(SPORTS.map(s => s.name)).forEach(name => {
    row = heading_(sh, row, name);
    row = table_(sh, row, "=IFERROR(QUERY('" + RAW.parametrar + "'!A:D, \"select B,C,D where A='" + name + "'\", 1), \"\")",
      3, 24, {});
  });
  sh.setColumnWidth(2, 240);
  sh.setColumnWidth(3, 240);
  sh.setColumnWidth(4, 640);
  sh.getRange("B:D").setWrap(true).setVerticalAlignment("top");
}
