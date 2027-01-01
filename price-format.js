// 価格の表示ルール。
// 2027-01-01 オーナー指示：HPでは全ての商品の価格を非表示にする。
// そのため、この共通部品は価格の数字・¥表記・価格帯を一切出さず、常に空文字を返す。
// 商品名・写真・説明文の表示には影響しない。価格表示を再開するときは、このファイルの
// text / html / has を元の整形処理に戻すこと（旧ルール：2026-10-19「¥1,200（税込）」形式、
// 価格が無い商品は「店頭表示中」）。
(function () {
  var NONE = "";
  function text(raw) { return ""; }
  function html(raw) { return ""; }
  function has(raw) { return false; }
  window.KoimariPrice = { text: text, html: html, has: has, NONE: NONE };
})();
