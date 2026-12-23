import streamlit as st

st.set_page_config(page_title="Gắp thú bông", page_icon="🧸", layout="wide")

# Ẩn khung mặc định của Streamlit để game chiếm trọn màn hình
st.markdown("""
<style>
header[data-testid="stHeader"], footer {display: none;}
[data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
[data-testid="stAppViewContainer"], .stApp {background: #ff9a8f;}
iframe {display: block; position: fixed; inset: 0; z-index: 1; width: 100% !important; height: 100dvh !important; border: 0;}
[data-testid="stMain"] {overflow: hidden;}
</style>
""", unsafe_allow_html=True)

# Toàn bộ game (HTML, CSS, JavaScript)
GAME = r'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Gắp thú bông</title>
<meta name="claude:search" content="A playable 3D Vietnamese arcade (game gắp thú, UFO catcher, crane game) opening on a lobby of games: a physical claw machine, a hard VIP claw, a wide physics claw full of themed blind boxes whose colours show the eye rarity, a box-merging shop, a bunny pinball where random slots light up, a physical coin pusher with a peg board and eight prize holes, blind boxes with twelve rarities of eyes, prize wheels, and three rooms to furnish and play in. 137 items to collect, coins, save codes, touch and keyboard controls, bright toy-like colours.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--ink:#4a1430;--room:#ff9a8f;--pink:#f2476a;--sun:#ffc935;--teal:#0b7f8c;--soft:#fff1ec}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html,body{height:100%}
body{margin:0;overflow:hidden;background:var(--room);color:var(--ink);font:500 16px/1.35 "Baloo 2",system-ui,sans-serif;-webkit-user-select:none;user-select:none}
button{font:700 16px/1.1 "Baloo 2",system-ui,sans-serif;color:var(--ink);background:#fff;border:0;cursor:pointer;touch-action:manipulation}
button:disabled{cursor:default;opacity:.55}
:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
h1,h2,h3,p{margin:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<style>
#cv{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:grab}
#cv:active{cursor:grabbing}
header{position:fixed;inset:0 0 auto;padding:max(10px,env(safe-area-inset-top)) 12px 10px;display:flex;flex-wrap:wrap;align-items:center;justify-content:flex-end;gap:8px;pointer-events:none}
header>*{pointer-events:auto}
h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.pill{min-height:44px;padding:0 14px;border-radius:22px;background:#fff;font-weight:700;display:flex;align-items:center;gap:7px;box-shadow:0 3px 0 #0002;white-space:nowrap}
.pill svg{width:22px;height:22px;flex:none}
.seg{display:flex;background:#fff;border-radius:22px;padding:4px;box-shadow:0 3px 0 #0002}
.seg button{min-height:44px;padding:0 12px;border-radius:18px;background:none;white-space:nowrap}
.seg button[aria-pressed=true]{background:var(--teal);color:#fff}
#hm{margin-right:auto}#rr_{order:4;flex:1 0 100%}#rr_ button{flex:1 1 auto;padding:0 6px;font-size:14px}
@media(min-width:760px){#rr_{order:0;flex:none}#rr_ button{padding:0 14px;font-size:16px}#hm{margin-right:0}header:has(#rr_:not([hidden])) #rr_{margin-right:auto}header:not(:has(#rr_:not([hidden]))) #hm{margin-right:auto}}
#nav{position:fixed;inset:calc(64px + max(0px,env(safe-area-inset-top) - 10px)) 0 0;overflow-y:auto;padding:6px 14px 24px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px;align-content:start;max-width:760px;margin:auto}
#nav h2{grid-column:1/-1;font-size:32px;font-weight:800;line-height:1.1;color:#fff;text-shadow:0 2px 0 #b32c49;padding:2px 4px}
#nav button{border-radius:26px;padding:8px 8px 13px;color:#fff;box-shadow:0 5px 0 #0002,inset 0 0 0 3px #fff5;display:grid;justify-items:center;gap:2px}
#nav button:active{transform:translateY(3px)}
#nav img{width:min(100%,100px);height:auto;display:block}#nav span{font-size:14px;font-weight:500;line-height:1.2;text-shadow:0 1px 2px #0004}#nav b{display:block;font-size:21px;font-weight:800}
#lbp{grid-column:1/-1;color:#fff;font-size:17px;padding:0 4px;text-shadow:0 1px 2px #0003}#nav #lbp b{display:inline;font-size:20px}
#lbm{grid-column:1/-1;background:#4a1430;color:#fff;border-radius:18px;padding:9px 16px;font-size:15px;line-height:1.3}
#nav p+button,#nav .w8{grid-column:1/-1;grid-template-columns:auto auto;align-items:center;justify-content:center;gap:16px;padding:4px 12px}
#nav p+button span,#nav .w8 span{text-align:left;font-size:16px}#nav p+button b,#nav .w8 b{font-size:30px}
@media(min-width:760px){#nav{grid-template-columns:repeat(3,minmax(0,1fr))}#nav img{width:150px}}
@media(max-width:385px){header{gap:6px}header .pill{padding:0 10px;gap:5px}}
#load{position:fixed;inset:0;display:grid;place-items:center;text-align:center;padding:30px;font-weight:700;font-size:20px;pointer-events:none}
</style>
<canvas id="cv" role="img" aria-label="Khung cảnh 3D của máy gắp thú và gian hàng. Kéo để xoay góc nhìn."></canvas>
<p id="load">Đang xếp thú vào tủ...</p>
<header>
  <h1>Gắp thú bông</h1>
  <button class="pill" id="hm" hidden><svg viewBox="0 0 24 24"><path d="M12 2.5L1.5 11.6h3V21h6v-6h3v6h6v-9.4h3z" fill="#f2476a"/></svg>Sảnh</button>
  <div id="rr_" class="seg" role="group" aria-label="Chọn phòng" hidden><button data-o="0">Phòng khách</button><button data-o="1">Sân vườn</button><button data-o="2">Tầng thượng</button></div>
  <span class="pill" aria-label="Số xu"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#e39a00"/><circle cx="12" cy="11" r="9.5" fill="#ffc935"/><path d="M12 5.5l1.7 3.6 3.9.5-2.9 2.7.8 3.9-3.5-1.9-3.5 1.9.8-3.9-2.9-2.7 3.9-.5z" fill="#e39a00"/></svg><b id="xu">15</b></span>
  <button class="pill" id="bs"><svg viewBox="0 0 24 24"><path d="M3 3h8v8H3zM13 3h8v8h-8zM3 13h8v8H3zM13 13h8v8h-8z" fill="#f2476a"/></svg><span id="cnt">0/137</span></button>
  <button class="pill" id="bo" aria-label="Cài đặt"><svg viewBox="0 0 24 24" fill="none" stroke="#4a1430" stroke-width="2.6" stroke-linecap="round"><path d="M4 7h16M4 17h16"/><circle cx="9" cy="7" r="2.6" fill="#fff"/><circle cx="15" cy="17" r="2.6" fill="#fff"/></svg></button>
</header>
<nav id="nav" aria-label="Chọn trò chơi" hidden></nav>
<style>
#ctl{position:fixed;inset:auto 0 0;padding:0 18px max(16px,env(safe-area-inset-bottom));display:grid;grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:"m m m" "j k g";gap:10px;align-items:end;pointer-events:none}
#ctl>*{pointer-events:auto}
#mid{grid-area:m;display:grid;gap:8px;justify-items:center;pointer-events:none}
#mid button{pointer-events:auto}
#msg{background:#4a1430;color:#fff;border-radius:18px;padding:7px 16px;text-align:center;line-height:1.25;font-size:15px;max-width:520px}
#rw{display:flex;gap:8px}#rw .seg button{padding:0 11px}
#nud{min-height:52px;padding:0 13px;background:var(--sun)}
#joy{grid-area:j;width:124px;height:124px;border-radius:50%;background:radial-gradient(circle,#c22b4e 0 26%,#fff 27% 60%,#ffe0da 61%);box-shadow:0 6px 0 #0003;position:relative;touch-action:none;cursor:pointer}
#joy svg{position:absolute;inset:0;fill:#f2476a}
#nub{position:absolute;left:50%;top:50%;width:62px;height:62px;margin:-34px 0 0 -31px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#ffd0d8 0 9%,#ff6d89 22%,#e02d55 70%,#b81b43);box-shadow:0 7px 0 #8f1230}
#go{grid-area:g;width:104px;height:104px;margin-bottom:10px;border-radius:50%;background:radial-gradient(circle at 40% 28%,#ffe48f,var(--sun) 55%);font-size:25px;font-weight:800;box-shadow:0 9px 0 #c98500,0 9px 0 6px #fff}
#kb8{grid-area:k;justify-self:center;align-self:center;min-height:52px}
#go small{display:block;font-size:14px;font-weight:700}
#go:active{transform:translateY(6px);box-shadow:0 3px 0 #c98500,0 3px 0 6px #fff}
#go:disabled{background:#f3d5cf;color:#93646f;opacity:1;box-shadow:0 9px 0 #cda59f,0 9px 0 6px #fff}
@media(min-width:760px){#ctl{grid-template-areas:"j m g" "j k g";padding:0 34px 26px}#rw .seg button{padding:0 15px}#joy{width:150px;height:150px}#nub{width:74px;height:74px;margin:-41px 0 0 -37px}#go{width:124px;height:124px}}
@media(max-height:520px){#msg{font-size:13px;padding:4px 12px}}
</style>
<div id="ctl">
  <div id="mid"><p id="msg" role="status">Gạt cần cho càng đung đưa tới con thú bạn thích rồi bấm Gắp.</p>
    <div id="rw"><div id="vw" class="seg" role="group" aria-label="Góc nhìn"><button data-v="0" aria-pressed="true">Trước</button><button data-v="1" aria-pressed="false">Trái</button><button data-v="2" aria-pressed="false">Phải</button><button data-v="3" aria-pressed="false">Trên</button></div><button id="nud" class="pill">Huých</button></div></div>
  <div id="joy" role="application" aria-label="Cần gạt. Dùng phím mũi tên để di chuyển."><svg viewBox="0 0 100 100"><path d="M50 4l6 8H44zM50 96l6-8H44zM4 50l8-6v12zM96 50l-8-6v12z"/></svg><div id="nub"></div></div>
  <button id="kb8" class="pill" hidden>Kho hộp</button>
  <button id="go">Gắp</button>
</div>
<style>
.sheet{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:min(640px,100%);background:#fff;border-radius:28px 28px 0 0;padding:14px 16px max(18px,env(safe-area-inset-bottom));text-align:center}
.sr{display:grid;grid-template-columns:52px minmax(0,1fr) 52px;align-items:center;gap:8px}
.sr>button{width:52px;height:52px;border-radius:50%;background:var(--soft);display:grid;place-items:center}.sr svg{width:24px;fill:var(--ink)}
.sheet h2{font-size:24px;font-weight:800;line-height:1.1}
.figs{display:flex;justify-content:center;gap:6px;margin:6px 0}
.figs span{width:62px;height:62px;border-radius:16px;background:var(--soft)}.figs img{width:100%;display:block}
.no img{filter:brightness(0);opacity:.16}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-bottom:10px}
.chips span{background:var(--soft);border-radius:14px;padding:5px 11px;font-weight:700;font-size:15px}
.chips .ok{background:#c9f0dc;color:#0c5436}
.bt{display:flex;flex-wrap:wrap;gap:8px}
.bt button{flex:1 1 auto;min-height:50px;border-radius:18px;background:var(--soft);padding:0 14px}
.bt .pri,.pri{background:var(--pink)!important;color:#fff!important}
#fe{flex-wrap:wrap}#fe button{flex:none}
#tk{background:var(--sun)}.pri2{background:#5b57d6!important;color:#fff!important}
#pgs{background:var(--soft);box-shadow:none;margin-bottom:8px}#pgs button{flex:1 1 auto;padding:0 5px;font-size:15px}
.wh{color:#0a6a76;font-weight:700!important;margin-top:3px}
.lk{background:none;text-decoration:underline;text-underline-offset:3px;min-height:44px;padding:0 12px}
.dots{display:flex;flex-wrap:wrap;justify-content:center;gap:3px;margin:5px auto 0;width:64px}.dots u{width:8px;height:8px;border-radius:50%;background:#4a143022}
#ub.v5{background:#ffd9e0}#ub.v6{background:#dff4ff}#ub.v7{background:#efe0ff}#ub.v10{background:#d9ffe8}#ub.v11{background:#e2d6ff}
</style>
<section id="sp" class="sheet" hidden aria-label="Gian hàng blind box">
  <div class="seg" id="pgs" role="group" aria-label="Kệ"><button data-c="0">Đồ ăn</button><button data-c="1">Thiên nhiên</button><button data-c="2">Lễ hội</button><button data-c="3">Mimo, Bủm</button></div>
  <div class="sr"><button id="pv" aria-label="Hộp trước"><svg viewBox="0 0 24 24"><path d="M16 3v18L5 12z"/></svg></button><div><h2 id="sn"></h2><p id="sd"></p></div><button id="nx" aria-label="Hộp sau"><svg viewBox="0 0 24 24"><path d="M8 3v18l11-9z"/></svg></button></div>
  <div class="figs" id="sf"></div><div class="chips" id="sc"></div>
  <div class="bt"><button id="tr" class="pri">Đổi thú lấy hộp</button><button id="dp" class="pri2"></button><button id="tk"></button><button id="sl">Bán thú lấy xu</button><button id="er">Tỉ lệ mắt</button></div>
</section>
<section id="wp" class="sheet" hidden aria-label="Vòng quay may mắn"><h2 id="wh"></h2><p id="wx" role="status" style="margin:2px 0 10px"></p><div class="seg" id="wv" role="group" aria-label="Loại vòng quay" style="background:var(--soft);box-shadow:none;margin-bottom:10px"><button data-w="0" aria-pressed="true" style="flex:1">Vui</button><button data-w="1" aria-pressed="false" style="flex:1">Vàng</button><button data-w="2" aria-pressed="false" style="flex:1">Huyền Thoại</button></div><div class="bt"><button id="wg" class="pri"></button><button id="wo" hidden>Qua mở hộp</button></div></section>
<style>
.gm{position:fixed;inset:auto 0 0;padding:0 14px max(16px,env(safe-area-inset-bottom));display:grid;gap:10px;max-width:620px;margin:auto;pointer-events:none}.gm>*{pointer-events:auto}
.gm>p{background:#4a1430;color:#fff;border-radius:18px;padding:7px 16px;text-align:center;font-size:15px;line-height:1.25;justify-self:center;pointer-events:none}
.gr3{display:flex;justify-content:space-between;align-items:center;gap:10px}
#bc{display:grid;grid-template-columns:repeat(3,42px);gap:4px;background:#fff;border-radius:18px;padding:7px;box-shadow:0 4px 0 #0002}
#bc b{height:36px;border-radius:11px;background:var(--soft);display:grid;place-items:center;font-size:20px;font-weight:800}#bc .h{background:#58c98a;color:#fff}#bc .l{background:var(--sun);color:var(--ink)}
#bg,#pb{flex:none;width:112px;height:112px;margin:0 6px 9px 0;border-radius:50%;background:radial-gradient(circle at 40% 28%,#ffe48f,var(--sun) 55%);font-size:24px;font-weight:800;box-shadow:0 9px 0 #c98500,0 9px 0 6px #fff;touch-action:none}
#bg small,#pb small{display:block;font-size:14px}#bg:active,#pb:active{transform:translateY(6px);box-shadow:0 3px 0 #c98500,0 3px 0 6px #fff}
#pl{position:relative;width:96px;height:140px;border-radius:26px;background:#fff;box-shadow:0 4px 0 #0002;touch-action:none;overflow:hidden;font-size:13px;display:grid;align-content:end;justify-items:center;padding-bottom:6px}
#pp{position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(#ffc935,#f2476a);opacity:.55}#pk{position:absolute;top:8px;left:18px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#ffd0d8 0 9%,#ff6d89 22%,#e02d55 70%,#b81b43);box-shadow:0 5px 0 #8f1230}#pl span{position:relative}
#bl{font-weight:800;color:#fff;text-shadow:0 1px 3px #0007;font-size:18px;text-align:center;line-height:1.15}
.lamp{flex:none;background:#fff;border-radius:18px;padding:9px 13px;box-shadow:0 4px 0 #0002;font-weight:700}#pls{display:flex;justify-content:center;gap:7px;background:#fff;border-radius:26px;padding:7px 10px;justify-self:center;box-shadow:0 4px 0 #0002}#pls u{width:40px;height:40px;border-radius:50%;background:#efe6ee;color:#8a7482;display:grid;place-items:center;text-decoration:none;font-weight:800;font-size:15px}#pls .on{background:var(--c);color:#3a0f24;box-shadow:inset 0 3px 0 #fff8}
.lamp strong{display:block;font-size:24px;font-weight:800;line-height:1.1;font-variant-numeric:tabular-nums}#bp,#px2{color:#0b7a4b;font-weight:800;min-height:20px;display:block;line-height:20px}#px2{font-size:14px}.mdl{display:grid;gap:8px;justify-items:center}.gm .pill{padding:0 12px;font-size:15px}
@media(max-width:374px){.gm .pill{padding:0 9px;font-size:13px}.gm .lamp{padding-left:9px;padding-right:9px;font-size:13px}#bt4{font-size:12px!important}}
#bt4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;background:#fff;border-radius:18px;padding:5px;box-shadow:0 4px 0 #0002;font-size:13px;text-align:center;line-height:1.2}#bt4 div{border-radius:13px;padding:5px 2px}#bt4 b{display:block;font-size:16px;font-weight:800}#bt4 .on{background:var(--sun);box-shadow:inset 0 0 0 3px #4a1430}
#jw{position:fixed;inset:0;background:#2a1038d9;display:grid;place-content:center;justify-items:center;gap:18px;padding:20px}#jt{color:#fff;font-size:23px;font-weight:800;text-align:center;line-height:1.2;max-width:330px}#jx{position:relative;width:min(300px,78vw);aspect-ratio:1}#jx i{position:absolute;left:50%;top:-14px;margin-left:-16px;border:16px solid transparent;border-top:30px solid #fff;z-index:2}
#jd{width:100%;height:100%;border-radius:50%;border:9px solid #ffd54a;background:conic-gradient(#ffc21f 0 72deg,#4fb8ec 0 144deg,#ff5f9a 0 216deg,#8fd16a 0 288deg,#9d7bef 0);position:relative}#jd b{position:absolute;left:50%;top:50%;width:46%;transform-origin:0 50%;text-align:right;padding-right:12px;font-size:19px;font-weight:800;line-height:24px;margin-top:-12px;color:#3a0f24}#jd b:nth-child(1){transform:rotate(-54deg)}#jd b:nth-child(2){transform:rotate(18deg)}#jd b:nth-child(3){transform:rotate(90deg)}#jd b:nth-child(4){transform:rotate(162deg)}#jd b:nth-child(5){transform:rotate(234deg)}
#pw{font-size:30px;font-weight:800;color:#fff;text-shadow:0 2px 5px #0007;position:absolute;justify-self:center;top:-44px;text-align:center}
</style>
<section id="mp" class="gm" hidden aria-label="Bắn bi"><p id="bm" role="status"></p>
<div id="bt4"><div id="b4"><b>4 ô</b>Blind box</div><div id="b3"><b>3 ô</b>Mắt nước+</div><div id="b2"><b>2 ô</b>Mắt ruby+</div><div id="b1"><b>1 ô</b>Kim cương+</div></div>
<div class="gr3"><div class="lamp">Điểm của bạn<strong class="dm"></strong><span id="bp"></span></div><div class="mdl"><button id="br" class="pill" hidden>Đổi đèn (2 xu)</button><button id="go5" class="pill hot" hidden>Mở hộp</button></div><button id="bg">Chơi<small>5 xu</small></button><button id="pl" aria-label="Lò xo. Kéo xuống rồi thả." hidden><i id="pp"></i><i id="pk"></i><span>Kéo xuống</span></button></div></section>
<section id="pu" class="gm" hidden aria-label="Tháp xu"><p id="pm" role="status"></p><span id="pw"></span><div id="pls" aria-label="Sáu loại bi đã gom"></div><div class="gr3"><div class="lamp">Điểm của bạn<strong class="dm"></strong><span id="px2"></span></div><button id="ps" class="pill">Lắc</button><button id="pb">Thả<small>5 xu</small></button></div></section>
<div id="jw" hidden role="status"><div id="jt"></div><div id="jx"><i></i><div id="jd"><b>JACKPOT</b><b>Mưa xu</b><b>5 bi</b><b>1.000</b><b>Tháp xu</b></div></div></div>
<style>
#rp{position:fixed;inset:auto 0 0;padding:0 10px max(16px,env(safe-area-inset-bottom));display:grid;gap:8px;justify-items:center;pointer-events:none}#rp>*{pointer-events:auto}
#rm{background:#4a1430;color:#fff;border-radius:18px;padding:7px 16px;text-align:center;font-size:15px;line-height:1.25;pointer-events:none}
#rp .rr{display:flex;flex-wrap:wrap;justify-content:center;gap:7px}#rp .pill{padding:0 13px}.hot{background:var(--sun)}
.gr.two{grid-template-columns:repeat(2,minmax(0,1fr))}.gr.two img{width:min(100%,120px)}.gr.two button{width:calc(100% - 12px);min-height:44px;border-radius:14px;background:var(--soft);margin-top:8px}
#vt{width:100%;height:130px;border:2px solid #4a143033;border-radius:16px;padding:10px;font:16px/1.3 ui-monospace,monospace;background:#fff;color:var(--ink);resize:none;-webkit-user-select:text;user-select:text;overflow-wrap:anywhere}
#bb{position:fixed;left:0;top:0;background:#fff;border-radius:18px;padding:6px 13px;font-weight:700;pointer-events:none;opacity:0;transition:opacity .2s;box-shadow:0 3px 0 #0002;white-space:nowrap}
</style>
<div id="bb" aria-hidden="true"></div>
<div id="rp" hidden><p id="rm" role="status"></p><div class="rr"><div class="seg" id="rv" role="group" aria-label="Cách chơi"><button data-r="0" aria-pressed="true">Chọi</button><button data-r="1" aria-pressed="false">Ngắm</button><button data-r="2" aria-pressed="false">Xây nhà</button></div></div>
<div class="rr" id="r1"><button class="pill" id="rk">Chọn bé</button><button class="pill" id="ra">Hoạt động</button><button class="pill hot" id="rs1">Tiệm</button></div>
<div class="rr"><button class="pill" id="ax" hidden>Dừng</button></div>
<div class="rr" id="r2" hidden><button class="pill" id="ro">Xoay</button><button class="pill" id="rc">Cất</button><button class="pill" id="rw_">Kho đồ</button><button class="pill hot" id="rs2">Tiệm</button></div></div>
<section id="fc" class="sheet" hidden><h2 id="fn"></h2><p id="ft"></p><div class="figs" id="fe"></div><div class="bt"><button id="fx" class="pri">Xong</button></div></section>
<section id="ub" class="sheet" hidden aria-live="polite"><h2 id="un"></h2><p id="ut" style="margin:4px 0 12px"></p><div class="bt"><button id="uo" class="pri"></button></div></section>
<style>
#win{position:fixed;left:50%;top:40%;width:250px;margin:-150px 0 0 -125px;background:#fff;border-radius:30px;padding:16px 18px 20px;text-align:center;box-shadow:0 10px 0 #0002;transform:scale(0);visibility:hidden;transition:transform .3s cubic-bezier(.3,1.6,.5,1),visibility .3s;pointer-events:none}
#win.on{transform:none;visibility:visible}
#win img{width:170px;height:170px;display:block;margin:auto}
#win b{display:block;font-size:27px;font-weight:800;line-height:1.1}
#win.sec{background:var(--sun)}
dialog{border:0;padding:max(20px,env(safe-area-inset-top)) 20px 20px;margin:0 0 0 auto;width:min(440px,100%);height:100%;max-height:none;max-width:none;background:var(--soft);color:var(--ink);overflow-y:auto}
dialog::backdrop{background:#4a143099}
dialog h2{font-size:28px;font-weight:800;line-height:1.1}
dialog h3{font-size:20px;font-weight:800;margin:20px 0 8px}
.hd{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px}
.hd button{min-height:44px;padding:0 18px;border-radius:22px;flex:none}
.gr{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.gr li{position:relative;background:#fff;border-radius:18px;padding:6px 4px 10px;text-align:center;line-height:1.15;font-weight:700;font-size:15px}
.gr li.s{background:var(--sun)}
.gr img{display:block;width:min(100%,96px);margin:auto}
.gr small{display:block;font-size:13px;font-weight:500}
.gr i{position:absolute;top:6px;right:6px;background:var(--teal);color:#fff;border-radius:12px;padding:4px 8px;font:700 13px/1 "Baloo 2",sans-serif}
.gr li.on{box-shadow:inset 0 0 0 4px var(--pink)}
.gr.pick li{padding:0}.pick button{width:100%;min-height:100%;border-radius:18px;padding:6px 4px 10px;font-size:15px;line-height:1.15}.pick li.on button{box-shadow:inset 0 0 0 4px var(--pink)}
.gr .st{display:flex;justify-content:center;align-items:center;gap:6px;margin-top:6px}
.gr .st button{width:44px;height:44px;border-radius:14px;background:var(--soft);font-size:24px}
.ft{position:sticky;bottom:-20px;margin:14px -20px -20px;padding:12px 20px 18px;background:var(--soft);box-shadow:0 -3px 0 #0001}
fieldset{border:0;margin:0 0 18px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
legend{padding:0 0 6px;font-weight:700}
fieldset label{position:relative;min-height:48px;display:grid;place-items:center;background:#fff;border-radius:16px;font-weight:700}
fieldset input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
fieldset label:has(:checked){background:var(--teal);color:#fff}
fieldset label:has(:focus-visible){outline:3px solid var(--ink)}
.act{display:grid;gap:8px}.act button{min-height:48px;border-radius:16px}
.big{margin-top:12px}.big button{text-align:left;padding:12px 16px;font-weight:500;line-height:1.3;background:#fff}.big b{display:block;font-size:19px;font-weight:800}
.tip{margin-top:16px;line-height:1.45}
</style>
<div id="win"><img id="wi" alt=""><b id="wn"></b><span id="wt"></span></div>
<dialog id="ds" aria-labelledby="h2s"><div class="hd"><h2 id="h2s">Bộ sưu tập</h2><button data-x>Đóng</button></div><p id="sum"></p><div id="shelf"></div></dialog>
<dialog id="dt" aria-labelledby="h2t"><div class="hd"><h2 id="h2t"></h2><button data-x>Đóng</button></div><p id="tp"></p><ul id="tg" class="gr" style="margin-top:12px"></ul><div class="ft"><div class="chips" id="tc"></div><div class="bt"><button id="ta">Chọn giúp tui</button><button id="tb" class="pri"></button></div></div></dialog>
<dialog id="de" aria-labelledby="h2e"><div class="hd"><h2 id="h2e">Tỉ lệ ra mắt</h2><button data-x>Đóng</button></div><p id="ep"></p><ul id="eg" class="gr" style="margin-top:12px"></ul></dialog>
<dialog id="dr" aria-labelledby="h2r"><div class="hd"><h2 id="h2r">Mời bé vào phòng</h2><button data-x>Đóng</button></div><p id="rs"></p><ul id="rl" class="gr pick" style="margin-top:12px"></ul></dialog>
<dialog id="dh" aria-labelledby="h2h"><div class="hd"><h2 id="h2h">Tiệm nội thất</h2><button data-x>Đóng</button></div><p id="hp"></p><div id="hl"></div></dialog>
<dialog id="da" aria-labelledby="h2a"><div class="hd"><h2 id="h2a">Hoạt động</h2><button data-x>Đóng</button></div><p id="dal"></p><div id="al" class="act big"><button data-a="feed"><b>Cho ăn</b>Thả đồ ăn, mấy bé chạy tới giành</button><button data-a="race"><b>Thi chạy</b>Chọn một bé để cổ vũ, về nhất là có xu</button><button data-a="pop"><b>Chọt bong bóng</b>20 giây, chọt càng nhiều càng tốt</button><button data-a="dance"><b>Tiệc nhảy</b>Bật nhạc cho cả phòng quẩy</button><button id="ru"><b>Tung hết lên</b>Cho mấy bé bay một vòng</button><button id="rg" aria-pressed="false"><b>Trọng lực mặt trăng</b>Bật lên là bay lơ lửng</button></div></dialog>
<style>
#nav .w8{grid-column:1/-1;grid-template-columns:auto auto;align-items:center;justify-content:center;gap:12px;padding:4px 12px}#nav .w8 b{font-size:25px;white-space:nowrap}#nav .w8 span{text-align:left;font-size:16px}#nav .w8 img{width:116px}.t8 .gr li>i{top:auto;bottom:86px}
@media(max-width:374px){#ctl{gap:6px}#kb8{padding:0 9px;font-size:14px}}
#l8{display:grid;gap:12px}.t8{background:#fff;border-radius:22px;padding:11px}.t8.z{padding:9px 11px;opacity:.72}.h8{display:flex;align-items:center;gap:9px;font-size:18px}.h8 i{width:34px;height:34px;border-radius:10px;color:#ffd54a;display:grid;place-items:center;font:800 20px/1 "Baloo 2",sans-serif;flex:none}.h8 b{flex:1}
.t8 .gr{margin-top:9px}.t8 .gr li{background:var(--soft);font-size:14px}.t8 .gr img{width:min(100%,84px);border-radius:9px;margin-bottom:5px}.t8 li button{display:block;width:calc(100% - 12px);min-height:44px;margin:7px 6px 0;border-radius:14px;background:var(--teal);color:#fff}
.m8{width:100%;min-height:48px;border-radius:16px;margin-top:9px;background:var(--sun)}.t8.z .m8{display:none}#g8{display:grid;justify-items:center;gap:6px;text-align:center;font-size:18px}#g8:not(:empty){background:#fff3c4;border-radius:22px;padding:12px;margin-bottom:12px}#g8 img{width:120px;border-radius:12px}
</style>
<dialog id="d8" aria-labelledby="h28"><div class="hd"><h2 id="h28">Kho và tiệm ghép hộp</h2><button data-x>Đóng</button></div><p style="margin-bottom:12px">Ba hộp cùng loại, chưa mở, ghép được 1 hộp hiếm hơn một bậc. Bộ của hộp mới lấy theo một trong ba hộp đem ghép.</p><div id="g8" role="status"></div><div id="l8"></div></dialog>
<dialog id="dk" aria-labelledby="h2k"><div class="hd"><h2 id="h2k">Kho đồ</h2><button data-x>Đóng</button></div><p id="ks"></p><ul id="kl" class="gr pick" style="margin-top:12px"></ul></dialog>
<dialog id="df" aria-labelledby="h2f"><div class="hd"><h2 id="h2f"></h2><button data-x>Đóng</button></div><p id="fp"></p><ul id="fg" class="gr" style="margin-top:12px"></ul><div class="ft"><div class="chips" id="fc_"></div><div class="bt"><button id="fa">Chọn giúp tui</button><button id="fb" class="pri">Đổi luôn</button></div></div></dialog>
<dialog id="dv" aria-labelledby="h2v"><div class="hd"><h2 id="h2v">Sao lưu</h2><button data-x>Đóng</button></div><p>Mã dưới đây chứa toàn bộ xu, thú, blind box và căn nhà của bạn. Chép ra Ghi chú để giữ. Muốn chuyển qua máy khác thì mở game ở máy đó, dán mã vào rồi bấm Nạp mã.</p><textarea id="vt" aria-label="Mã sao lưu" spellcheck="false" autocomplete="off" autocapitalize="off" style="margin:12px 0"></textarea><p id="vm" role="status" style="margin-bottom:12px;font-weight:700"></p><div class="bt"><button id="vc" class="pri">Chép mã</button><button id="vl" style="background:#fff">Nạp mã</button></div></dialog>
<dialog id="do" aria-labelledby="h2o"><div class="hd"><h2 id="h2o">Cài đặt</h2><button data-x>Đóng</button></div>
  <fieldset id="lv"><legend>Độ khó của máy thường</legend><label><input type="radio" name="lv" id="lv0">Dễ</label><label><input type="radio" name="lv" id="lv1">Vừa</label><label><input type="radio" name="lv" id="lv2">Khó</label></fieldset>
  <div class="act"><button id="bk" class="pri">Sao lưu và chuyển máy</button><button id="mix">Xáo thú trong tủ (10 xu)</button><button id="neu">Đổi lứa thú mới (15 xu)</button><button id="snd"></button><button id="rst">Chơi lại từ đầu</button></div>
  <p class="tip"><b>Càng gắp:</b> càng đung đưa theo tay gạt và đụng vào thú thật. Kẹp lệch thì thú trượt ra, may thì dính hai con một lúc.</p>
  <p class="tip"><b>Huých máy:</b> mỗi lượt được huých một lần. Thú sắp rớt có khi lăn vào máng, mà cũng có khi đang kẹp lại văng ra.</p>
  <p class="tip"><b>Hụt nhiều lần liên tiếp</b> thì càng sẽ "sung", lượt kế kẹp chắc hơn hẳn.</p>
  <p class="tip"><b>Thưởng xu:</b> thường 2, hiếm 4, siêu hiếm 10, secret 30, thú VIP 8. Dính hai con một lượt được thêm 5.</p>
  <p class="tip"><b>Điểm:</b> bắn bi và tháp xu đều cho điểm. Đem điểm qua gian hàng đổi blind box, từ 5.000 điểm một hộp, hộp càng hiếm càng cao.</p>
  <p class="tip"><b>Bắn bi:</b> máy sáng ngẫu nhiên 4 ô (40%), 3 ô (30%), 2 ô (20%) hoặc 1 ô (10%). Không ưng thì trả 2 xu để đổi đèn. Va chạm từ lần thứ 10 được nhân đôi điểm, từ lần 20 được nhân ba.</p>
  <p class="tip"><b>Tháp xu:</b> xu lọt lỗ nào thì trò của lỗ đó chạy ngay. Từ trái qua: <b>Kho báu</b> (3 sao ra bi 500), <b>Bi 50</b>, <b>Thỏ nhảy</b> (giậm bàn cho xu đổ), <b>Đẩy mạnh</b> (bàn đẩy vươn xa 6 giây), <b>Tháp xu</b> (8 đồng), <b>Vòng quay</b> (10 ô bằng nhau: 1 ô bi 1.000, 2 ô 5 đồng, còn lại bi 20 đến 200), <b>Nhân đôi</b> (bi kế tiếp x2) và <b>Bi 100</b>. Mỗi lần thả 5 xu. Mỗi đồng rớt mép trước được 2 xu, rớt rãnh hai bên thì mất, còn bi rớt đâu cũng tính điểm. Đủ 6 loại bi được quay vòng lớn, 20% trúng Jackpot. Lắc nhiều quá bị khoá 8 giây.</p>
  <p class="tip"><b>Gắp blind box</b> (10 xu): màu vỏ hộp cho biết mắt bên trong, hộp càng hiếm càng nặng. Tỉ lệ hộp vào máy: bí ẩn 72%, nước 7%, xoáy 5%, sao 4%, tim 3,5%, mèo 2,7%, ruby 2%, lục bảo 1,5%, kim cương 1,1%, thiên hà 0,8%, cầu vồng 0,4%. Hụt 3 lượt liền thì lượt sau càng kẹp chắc hơn. Hộp gắp được nằm trong Kho hộp: mở ra, hoặc ghép 3 hộp cùng loại lấy 1 hộp hiếm hơn một bậc.</p>
  <p class="tip"><b>Bàn phím:</b> mũi tên hoặc WASD để gạt cần, phím cách để gắp, H để huých, 1 đến 4 để đổi góc nhìn.</p></dialog>

<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
<script>
if(!window.THREE)document.getElementById('load').textContent='Không tải được phần đồ hoạ 3D. Bạn kiểm tra mạng rồi tải lại trang nhé.';
else{
const $=i=>document.getElementById(i),TAU=Math.PI*2,rnd=(a,b)=>a+Math.random()*(b-a),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,k)=>a+(b-a)*k;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,V3=THREE.Vector3;

/* ================= Khuôn thú bông: mọi con là một quả cầu bán kính 1 ================= */
const D='#35161f',ball=new THREE.SphereGeometry(1,40,28),bit=new THREE.SphereGeometry(1,18,14),cone=new THREE.ConeGeometry(1,1,20,3),disc=new THREE.RingGeometry(.001,1,26,5);
class Khuon{
  constructor(){this.p=[];this.n=[];this.c=[];this.i=[]}
  add(g,m,col){const o=this.p.length/3,c=new THREE.Color(col),P=g.attributes.position,N=g.attributes.normal,v=new V3(),nm=new THREE.Matrix3().getNormalMatrix(m);
    for(let k=0;k<P.count;k++){v.fromBufferAttribute(P,k).applyMatrix4(m);this.p.push(v.x,v.y,v.z);v.fromBufferAttribute(N,k).applyMatrix3(nm).normalize();this.n.push(v.x,v.y,v.z);this.c.push(c.r,c.g,c.b)}
    for(const k of g.index.array)this.i.push(k+o)}
  body(c){this.add(ball,new THREE.Matrix4(),c)}
  m(x,y,z,a,b,c,rz=0,rx=0,ry=0){return new THREE.Matrix4().compose(new V3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),new V3(a,b,c))}
  s(x,y,z,a,b,c,col,rz,rx){this.add(bit,this.m(x,y,z,a,b,c,rz,rx),col)}
  s2(x,y,z,a,b,c,col,rz=0,rx){this.s(x,y,z,a,b,c,col,rz,rx);this.s(-x,y,z,a,b,c,col,-rz,rx)}
  k(x,y,z,r,h,col,rz,rx,flat=1){this.add(cone,this.m(x,y,z,r,h,r*flat,rz,rx),col)}
  k2(x,y,z,r,h,col,rz=0,rx,flat){this.k(x,y,z,r,h,col,rz,rx,flat);this.k(-x,y,z,r,h,col,-rz,rx,flat)}
  /* mảng màu ôm sát mặt cầu */
  d(x,y,a,b,col,rot=0,l=1,back=1){
    const c=new V3(x,y,back*Math.sqrt(Math.max(0,1-x*x-y*y))).normalize(),u=new V3(0,1,0).cross(c).normalize(),w=c.clone().cross(u),P=disc.attributes.position,o=this.p.length/3,q=new THREE.Color(col),v=new V3(),cs=Math.cos(rot),sn=Math.sin(rot);
    for(let k=0;k<P.count;k++){const e=P.getX(k)*a,f=P.getY(k)*b;v.copy(c).addScaledVector(u,e*cs-f*sn).addScaledVector(w,e*sn+f*cs).normalize();this.n.push(v.x,v.y,v.z);v.multiplyScalar(1+.009*l);this.p.push(v.x,v.y,v.z);this.c.push(q.r,q.g,q.b)}
    for(const k of disc.index.array)this.i.push(k+o)}
  d2(x,y,a,b,col,rot=0,l,back){this.d(x,y,a,b,col,rot,l,back);this.d(-x,y,a,b,col,-rot,l,back)}
  line(pts,w,col,z){const c=new THREE.CatmullRomCurve3(pts.map(([x,y])=>z?new V3(x,y,z):new V3(x,y,Math.sqrt(Math.max(0,1-x*x-y*y))).multiplyScalar(1.01)));this.add(new THREE.TubeGeometry(c,18,w,7),new THREE.Matrix4(),col)}
  smile(y,z,w=.13){this.line([[-w,y+.01],[-w*.55,y-.06],[0,y],[w*.55,y-.06],[w,y+.01]],.017,D,z)}
  eyes(y=.05,bl='#ff8fa0',x=.36){this.d2(x,y,.105,.135,D,0,2);for(const s of[-x,x]){this.d(s-.035,y+.05,.04,.045,'#fff',0,3);this.d(s+.035,y-.05,.02,.022,'#fff',0,3)}if(bl)this.d2(.62,y-.22,.13,.085,bl,0,1.5)}
  muz(col,nose=D,y=-.24,a=.34,b=.25){this.s(0,y,.86,a,b,.24,col);this.s(0,y+.1,1.07,.095,.07,.06,nose);this.smile(y-.06,1.095,.1)}
  t(x,y,z,R,r,col,rx=0,rz=0){this.add(new THREE.TorusGeometry(R,r,10,36),this.m(x,y,z,1,1,1,rz,rx),col)}
  y(x,y,z,a,b,h,col,rz=0){this.add(new THREE.CylinderGeometry(a,b,h,32),this.m(x,y,z,1,1,1,rz),col)}
  q(x,y,z,w,h,d,col){this.add(new THREE.BoxGeometry(w,h,d),this.m(x,y,z,1,1,1),col)}
  done(){if(this.w){const v=new V3();for(let i=0;i<this.p.length;i+=3){this.w(v.set(this.p[i],this.p[i+1],this.p[i+2]));this.p[i]=v.x;this.p[i+1]=v.y;this.p[i+2]=v.z}}
    const g=new THREE.BufferGeometry();for(const[n,a]of[['position',this.p],['normal',this.n],['color',this.c]])g.setAttribute(n,new THREE.Float32BufferAttribute(a,3));g.setIndex(this.i);return g}
}
const T=[
{n:'Gấu nâu',k:0,f(b){b.body('#b9713a');b.s2(.66,.74,0,.32,.32,.2,'#b9713a');b.s2(.67,.75,.14,.2,.2,.1,'#efbd87');b.muz('#f5d3a5');b.eyes()}},
{n:'Thỏ hồng',k:0,f(b){b.body('#ffb0c6');b.s2(.36,1.25,0,.21,.58,.15,'#ffb0c6',-.16);b.s2(.37,1.25,.1,.11,.42,.08,'#ffe1e9',-.16);b.s(0,-.12,1.02,.08,.055,.05,'#d6336c');b.smile(-.2);b.eyes(.05,'#ff7d9d')}},
{n:'Mèo mướp',k:0,f(b){b.body('#f2a848');b.k2(.58,.92,0,.32,.55,'#f2a848',-.42,0,.6);b.k2(.57,.9,.1,.2,.36,'#ffd3c2',-.42,0,.5);b.d(0,.8,.07,.22,'#c97a1c');b.d2(.24,.78,.055,.17,'#c97a1c');b.d2(.92,.02,.14,.04,'#c97a1c');b.d2(.9,-.16,.13,.04,'#c97a1c');b.muz('#fff3df','#d6496a',-.24,.28,.2);b.eyes(.06,0)}},
{n:'Gà con',k:0,f(b){b.body('#ffd83a');b.s(0,1.1,0,.07,.2,.07,'#ffb31a',.1);b.s(.12,1.06,0,.06,.16,.06,'#ffb31a',-.6);b.s2(1,-.1,0,.12,.4,.3,'#ffc71f',.3);b.k(0,-.1,1.08,.17,.3,'#f4771c',0,1.57,.8);b.eyes(.08)}},
{n:'Ếch xanh',k:0,f(b){b.body('#6ccb5f');b.s2(.46,.84,.28,.3,.3,.3,'#6ccb5f');b.s2(.47,.88,.42,.21,.21,.2,'#fff');b.s2(.46,.89,.55,.12,.13,.1,D);b.s2(.42,.95,.63,.035,.035,.03,'#fff');b.d(0,-.62,.62,.42,'#dcf6bb');b.line([[-.42,-.06],[-.2,-.2],[0,-.23],[.2,-.2],[.42,-.06]],.022,D);b.d2(.62,-.12,.12,.08,'#ff8fa0')}},
{n:'Heo hồng',k:0,f(b){b.body('#ff9fb3');b.k2(.6,.86,.1,.28,.46,'#f0809a',-.6,.5,.5);b.s(0,-.14,.98,.28,.21,.16,'#ffc4d0');b.s2(.1,-.14,1.13,.045,.075,.03,'#b33a58');b.smile(-.46,0,.1);b.eyes(.12,'#ff7089')}},
{n:'Cánh cụt',k:0,f(b){b.body('#35507a');b.d2(.3,.08,.42,.46,'#fff');b.d(0,-.42,.72,.55,'#fff');b.s2(1,-.1,0,.12,.42,.26,'#2a4166',.3);b.k(0,-.1,1.08,.13,.26,'#ff9a1f',0,1.57,.7);b.eyes(.08)}},
{n:'Bò sữa',k:0,f(b){b.body('#fffaf2');b.s2(1,.42,0,.3,.15,.12,'#3a2b35',-.25);b.k2(.4,1.02,0,.1,.3,'#f0cf96',-.25);b.d(.5,.42,.42,.36,'#3a2b35',.4);b.d(-.72,-.45,.3,.24,'#3a2b35',.3);b.d(.2,.3,.6,.5,'#3a2b35',0,1,-1);b.s(0,-.3,.84,.42,.27,.24,'#ffc0c8');b.s2(.15,-.24,1.06,.045,.06,.03,'#b9566b');b.eyes(.1,0);b.d(.36,.1,.15,.18,'#fffaf2',0,1.4)}},
{n:'Cừu bông',k:0,f(b){b.body('#fff6ea');for(let i=0;i<9;i++){const a=i/9*TAU;b.s(Math.sin(a)*.72,.62+Math.abs(Math.cos(a))*.1,Math.cos(a)*.72*.8,.33,.3,.33,'#fffdf7')}b.s(0,.95,0,.5,.3,.5,'#fffdf7');b.d(0,-.14,.68,.62,'#f3cdb0');b.s2(1.02,.1,.1,.3,.14,.12,'#f3cdb0',-.35);b.s(0,-.2,1,.07,.05,.05,'#b9566b');b.smile(-.28);b.eyes(0)}},
{n:'Gấu trúc',k:1,f(b){b.body('#fff');b.s2(.66,.74,0,.31,.31,.2,'#2b2430');b.d2(.38,.06,.22,.28,'#2b2430',-.5);b.d2(.35,.08,.095,.115,'#fff',0,2);b.d2(.34,.07,.065,.085,D,0,3);b.s(0,-.18,1.01,.1,.065,.05,D);b.smile(-.28);b.d2(.64,-.24,.13,.08,'#ff9fae')}},
{n:'Cáo cam',k:1,f(b){b.body('#f57c32');b.k2(.6,.98,0,.34,.68,'#f57c32',-.4,0,.6);b.k2(.6,.96,.1,.2,.42,'#3b1a22',-.4,0,.5);b.d2(.52,-.42,.5,.42,'#fff4e6',-.5);b.d(0,-.5,.4,.4,'#fff4e6');b.s(0,-.18,1.03,.1,.07,.06,D);b.smile(-.3);b.eyes(.1,0)}},
{n:'Bạch tuộc',k:1,f(b){b.body('#2fc4c4');for(let i=0;i<8;i++){const a=(i+.5)/8*TAU;b.s(Math.sin(a)*.72,-.78,Math.cos(a)*.72,.27,.27,.27,i%2?'#2fc4c4':'#1ca8ad')}b.d(.4,.74,.13,.1,'#9cefe8');b.d(.12,.88,.08,.07,'#9cefe8');b.d(-.55,.62,.1,.08,'#9cefe8');b.s(0,-.2,1,.1,.1,.06,'#0a6a73');b.eyes(.04)}},
{n:'Capybara',k:1,f(b){b.body('#bd8a57');b.s2(.62,.78,0,.17,.2,.12,'#8a5c36');b.s(0,-.2,.82,.46,.34,.32,'#96663c');b.s2(.15,-.06,1.09,.06,.04,.04,D);b.line([[-.14,-.29],[0,-.35],[.14,-.29]],.018,D,1.12);b.d2(.5,.16,.12,.05,D,0,2);b.s(0,1.17,0,.24,.21,.24,'#ff9a1f');b.s(.1,1.4,0,.13,.035,.07,'#3f9c45',.4)}},
{n:'Koala',k:1,f(b){b.body('#9fb0c0');b.s2(.92,.52,-.05,.42,.42,.2,'#9fb0c0');b.s2(.93,.52,.1,.28,.28,.12,'#f7d5dc');b.s(0,-.06,1,.15,.23,.13,'#38404d');b.smile(-.42);b.eyes(.1)}},
{n:'Hổ con',k:1,f(b){b.body('#ffa02e');b.s2(.66,.74,0,.3,.3,.2,'#ffa02e');b.s2(.67,.75,.13,.18,.18,.1,'#fff0d9');b.d(0,.72,.2,.05,D);b.d(0,.57,.16,.045,D);b.d(0,.85,.13,.045,D);b.d2(.92,.12,.13,.045,D,.2);b.d2(.94,-.08,.13,.045,D);b.muz('#fff6e6','#e0566f',-.26);b.eyes(.08,0)}},
{n:'Cá nóc',k:1,f(b){b.body('#ffd65c');b.d(0,-.6,.95,.65,'#fff8e2');for(const[x,y]of[[-.5,.75],[0,.95],[.5,.75],[-.85,.4],[.85,.4]]){const z=Math.sqrt(Math.max(0,1-x*x-y*y));b.k(x*1.06,y*1.06,z*1.06,.07,.22,'#f0a52a',-Math.atan2(x,y),z*.8)}b.s2(1.05,-.08,0,.26,.17,.07,'#ffb03a',-.4);b.s(0,-.22,1,.12,.09,.07,'#f0788a');b.s(0,-.22,1.06,.05,.035,.03,D);b.eyes(.08)}},
{n:'Nhím con',k:1,f(b){b.body('#8a6248');for(let i=0;i<46;i++){const y=1-(i+.5)/46*1.75,r=Math.sqrt(1-y*y),a=i*2.4,x=Math.cos(a)*r,z=Math.sin(a)*r;if(z>.35&&y<.72)continue;const g=new THREE.Matrix4().compose(new V3(x,y,z).multiplyScalar(1.08),new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),new V3(x,y,z).normalize()),new V3(.13,.34,.13));b.add(cone,g,i%2?'#6b4731':'#a37a5a')}b.d(0,-.12,.8,.66,'#f8dcbb');b.s(0,-.12,1.04,.1,.09,.1,D);b.smile(-.3);b.eyes(.08)}},
{n:'Kỳ lân',k:2,f(b){b.body('#fff');b.k2(.55,.94,0,.18,.42,'#fff',-.4);b.k(0,1.22,.22,.15,.72,'#ffc935',0,.2);for(const[x,y,z,c]of[[-.32,.86,.4,'#ff7796'],[.05,.93,.42,'#ffc935'],[.38,.82,.4,'#38c6c6'],[-.75,.6,.05,'#38c6c6'],[-.92,.25,0,'#ff7796'],[-.98,-.1,-.05,'#ffc935']])b.s(x,y,z,.24,.2,.22,c);b.s(0,-.32,.86,.36,.23,.2,'#ffd9e4');b.s2(.12,-.28,1.05,.03,.045,.02,'#c94f74');b.eyes(.04)}},
{n:'Rồng con',k:2,f(b){b.body('#ea3a56');b.k2(.45,1.05,0,.13,.55,'#ffc935',-.35);for(const z of[.35,0,-.35,-.7])b.k(0,1.02-Math.abs(z)*.32,z,.14,.32,'#ffc935',0,z,.7);b.s2(1.02,.12,0,.14,.32,.24,'#ffc935',-.5);b.s(0,-.3,.84,.42,.28,.26,'#ffdc90');b.s2(.14,-.2,1.07,.045,.04,.03,'#a9142f');b.k2(.17,-.5,1.0,.05,.13,'#fff',3.14);b.eyes(.1,'#ff9a5f')}},
{n:'Axolotl',k:2,f(b){b.body('#ffc2d6');for(const[y,r]of[[.5,.75],[.16,1.15],[-.18,1.55]]){b.s2(1.08,y+.12,-.08,.36,.085,.09,'#ef5a8a',1.57-r);b.s2(1.22,y+.2,-.08,.1,.1,.1,'#ff8db2')}b.line([[-.3,-.16],[-.15,-.25],[0,-.27],[.15,-.25],[.3,-.16]],.02,D);b.eyes(.04,'#ff86a8',.46);b.d(.2,.78,.06,.05,'#ff9dbd');b.d(-.1,.85,.05,.04,'#ff9dbd')}},
/* Ba bé secret: nhân vật tự thiết kế */
{n:'Bé Sao',k:3,f(b){b.body('#ffe3c9');b.s(0,.34,-.2,1.04,.86,.95,'#2a4a9c');for(const[x,y]of[[-.5,.8],[.45,.86],[0,1.02],[-.85,.45],[.86,.5]])b.s(x,y+.08,.32,.06,.06,.06,'#ffe27a');for(let i=0;i<5;i++)b.k(Math.sin(i/5*TAU)*.17,1.42+Math.cos(i/5*TAU)*.17,0,.11,.26,'#ffd23b',-i/5*TAU,0,.7);b.s(0,1.42,0,.15,.15,.1,'#ffd23b');for(const s of[-1,1])b.line([[s*.36-.12,-.02],[s*.36,.07],[s*.36+.12,-.02]],.026,D);b.line([[-.1,-.24],[0,-.31],[.1,-.24]],.02,D);b.d2(.58,-.2,.14,.09,'#ff9d8c')}},
{n:'Bé Mây',k:3,f(b){b.body('#ffe8d8');for(const[x,y,z,r]of[[0,.98,.1,.48],[-.55,.8,.12,.42],[.55,.8,.12,.42],[-.92,.35,0,.36],[.92,.35,0,.36],[-.5,.6,-.6,.5],[.5,.6,-.6,.5],[0,.2,-.75,.55],[0,1.3,-.1,.28]])b.s(x,y,z,r,r*.9,r,'#e4f3ff');b.s(.95,.72,.25,.1,.16,.08,'#ff7f8f',-.7);b.s(.68,.92,.4,.1,.16,.08,'#ffd23b',-.7);b.d2(.33,-.04,.075,.075,D,0,2);b.d2(.31,-.01,.026,.026,'#fff',0,3);b.d(0,-.27,.055,.065,'#e0607a',0,2);b.d2(.56,-.24,.15,.1,'#ffb0a8')}},
{n:'Bé Dâu',k:3,f(b){b.body('#ffdcc4');b.s(0,.36,-.18,1.05,.88,.96,'#f03a52');for(const[x,y,z]of[[-.45,.95,.42],[.1,1.02,.44],[.55,.85,.42],[-.85,.6,.3],[.88,.45,.32]])b.s(x,y,z,.045,.07,.045,'#ffe9a8');for(let i=0;i<6;i++){const a=i/6*TAU;b.s(Math.sin(a)*.32,1.2,Math.cos(a)*.32-.1,.3,.07,.14,'#49b04f',0,0);}b.s(0,1.36,-.1,.06,.2,.06,'#2f8f3a',.2);b.d(-.34,-.02,.075,.09,D,0,2);b.d(-.36,.02,.028,.03,'#fff',0,3);b.line([[.23,-.01],[.34,-.07],[.45,-.01]],.026,D);b.line([[-.13,-.22],[0,-.32],[.13,-.22]],.02,D);b.d(.05,-.35,.05,.045,'#ff6f86',0,1.5);b.d2(.58,-.22,.14,.09,'#ff8f8f')}}
];
/* ================= Quà của máy VIP ================= */
const VIP=[
{n:'Gấu vàng',k:4,w:1,f(b){const g='#ffc62e';b.body(g);b.s2(.66,.74,0,.32,.32,.2,g);b.s2(.67,.75,.14,.2,.2,.1,'#fff0b8');b.muz('#fff0b8');b.eyes(.05,'#ff9d5c');for(const x of[-.3,0,.3])b.k(x,1.08+(x?0:.08),.1,.13,.4,'#f2476a');b.s(0,.95,.1,.42,.1,.3,'#f2476a')}},
{n:'Mèo thần tài',k:4,w:1,f(b){b.body('#fffaf0');b.k2(.58,.92,0,.32,.55,'#fffaf0',-.42,0,.6);b.k2(.57,.9,.1,.2,.36,'#f2476a',-.42,0,.5);b.line([[-.75,-.6],[-.4,-.76],[0,-.82],[.4,-.76],[.75,-.6]],.075,'#e02d45');b.s(0,-.84,.62,.17,.17,.13,'#ffc62e');b.d(0,.6,.2,.26,'#ffc62e');b.d(0,.6,.1,.15,'#f2476a',0,2);b.s(0,-.12,1.02,.07,.05,.05,'#f2476a');b.smile(-.22);for(const s of[-1,1])b.line([[s*.36-.12,.02],[s*.36,.11],[s*.36+.12,.02]],.026,D);b.d2(.62,-.18,.13,.085,'#ff8fa0')}},
{n:'Thỏ ngọc',k:4,w:1,f(b){b.body('#c9f2df');b.s2(.36,1.25,0,.21,.58,.15,'#c9f2df',-.16);b.s2(.37,1.25,.1,.11,.42,.08,'#7fd6b0',-.16);b.t(0,.95,0,.2,.07,'#ffd34d',1.57);b.s(0,1.02,.1,.12,.12,.12,'#fff');b.s(0,-.12,1.02,.08,.055,.05,'#1d9a78');b.smile(-.2);b.eyes(.05,'#ffa5b5');b.d(0,.5,.16,.16,'#ffd34d');b.d(.06,.53,.12,.12,'#c9f2df',0,2)}},
{n:'Rồng ngọc',k:4,w:.8,f(b){b.body('#1fb58f');b.k2(.45,1.08,0,.13,.6,'#ffd34d',-.35);b.k2(.68,.95,-.05,.08,.35,'#ffd34d',-.9);for(const z of[.35,0,-.35,-.7])b.k(0,1.02-Math.abs(z)*.32,z,.15,.36,'#f2476a',0,z,.7);b.s2(1.02,.12,0,.14,.34,.26,'#ffd34d',-.5);b.s(0,-.3,.84,.42,.28,.26,'#d8ffe9');b.s2(.14,-.2,1.07,.045,.04,.03,'#0d6b55');b.line([[-.3,-.24],[-.55,-.2],[-.72,-.34]],.03,'#ffd34d');b.line([[.3,-.24],[.55,-.2],[.72,-.34]],.03,'#ffd34d');b.eyes(.12,'#ffb36b')}},
{n:'Phượng hoàng',k:4,w:.4,f(b){b.body('#ff6a2b');for(let i=-2;i<=2;i++)b.s(i*.17,1.15-Math.abs(i)*.1,-.1,.09,.36,.09,['#ffd34d','#f2476a','#ffe89a','#f2476a','#ffd34d'][i+2],-i*.3);for(const[y,c]of[[.2,'#ffd34d'],[-.05,'#f2476a'],[-.3,'#ffb02e']])b.s2(1.08,y,-.1,.42,.12,.16,c,.5-y);b.d(0,-.45,.6,.42,'#ffe1a0');b.k(0,-.1,1.08,.13,.28,'#ffd34d',0,1.57,.8);b.eyes(.1,'#ffd34d')}},
{n:'Cá koi',k:4,w:1,f(b){b.body('#fff7ee');b.d(-.35,.62,.45,.34,'#f2542d',.4);b.d(.6,.2,.26,.34,'#f2542d',.2);b.d(.1,.2,.7,.5,'#f2542d',0,1,-1);b.d(-.75,-.3,.2,.2,'#2b2430');b.s2(1.06,-.1,0,.34,.22,.07,'#ffb79a',-.45);b.s(0,1.05,-.15,.07,.3,.34,'#f2542d',0,-.3);b.s(0,-.24,.99,.13,.09,.07,'#ff9d8c');b.s(0,-.24,1.05,.06,.035,.03,D);b.line([[-.2,-.28],[-.34,-.42]],.02,'#e8a02e');b.line([[.2,-.28],[.34,-.42]],.02,'#e8a02e');b.eyes(.08)}},
{n:'Rùa pha lê',k:4,w:1,f(b){b.body('#8fe3f2');b.s(0,.36,-.22,1.06,.84,.95,'#3aa7d8');for(const[x,y]of[[0,1.12],[-.5,.92],[.5,.92],[-.86,.55],[.86,.55]])b.s(x,y,.12,.21,.16,.24,'#d3f6ff');b.d(0,-.16,.7,.55,'#c9f4fb');b.smile(-.22);b.eyes(.02,'#ff9fb8')}},
{n:'Kỳ lân cầu vồng',k:4,w:.4,f(b){b.body('#ffe9f4');b.k2(.55,.94,0,.18,.42,'#ffe9f4',-.4);b.k(0,1.28,.22,.17,.85,'#ffd34d',0,.2);const c=['#ff5f7f','#ff9a3d','#ffd34d','#55cf83','#3fb7ea'];for(let i=0;i<10;i++){const a=-1.1+i*.245;b.s(Math.sin(a)*.98,Math.cos(a)*.95,.12-(i%2)*.3,.25,.22,.26,c[i%5])}b.s(0,-.32,.86,.36,.23,.2,'#ffc9dd');b.s2(.12,-.28,1.05,.03,.045,.02,'#c94f74');b.eyes(.04);b.d(.62,-.18,.09,.09,'#ffd34d',0,2)}},
{n:'Vé vàng',k:5,w:.9,ve:1,f(b){b.body('#ffcf45');b.d(0,.05,.72,.42,'#fff6d8');b.d(0,.05,.64,.35,'#f2476a',0,1.6);for(let i=0;i<5;i++)b.d(Math.sin(i/5*TAU)*.13,.05+Math.cos(i/5*TAU)*.13,.09,.09,'#ffe27a',0,2.6);b.d(0,.05,.11,.11,'#ffe27a',0,3);b.t(0,0,0,1.01,.05,'#e39a00',1.57)}},
{n:'Túi xu',k:5,w:1.1,xu:1,f(b){b.body('#a8432f');b.s(0,1.0,0,.34,.2,.34,'#a8432f');b.t(0,.88,0,.38,.07,'#ffcf45',1.57);for(let i=0;i<7;i++)b.s(Math.sin(i*.9)*.3,1.18+(i%3)*.04,Math.cos(i*.9)*.22,.15,.15,.05,'#ffcf45',i,i*.4);b.d(0,-.05,.42,.42,'#ffcf45');b.d(0,-.05,.32,.32,'#ffe894',0,1.8);b.d(0,-.05,.12,.2,'#e39a00',0,2.6)}}
];
/* ================= Blind box: 8 bộ, mỗi bộ 3 bé thường và 1 bé secret ================= */
const SK=['#ffdcc4','#ffe8d8','#f3c7a2','#ffd3bd'];
/* ----- các loại mắt, hiếm dần ----- */
const EYE=[{n:'Mắt thường',w:45,c:'#8a6a72',o:0},{n:'Mắt lé',w:18,c:'#3fa7d6',o:1},{n:'Mắt nước',w:13,c:'#4cc3f0',o:2},{n:'Mắt sao',w:9,c:'#f0a800',o:4},{n:'Mắt tim',w:7,c:'#f2476a',o:5},{n:'Mắt ruby',w:5,c:'#c9002f',o:7},{n:'Mắt kim cương',w:2,c:'#5bb8e8',o:9},{n:'Mắt cầu vồng',w:1,c:'#9a4fe0',o:11},
 {n:'Mắt xoáy',w:10,c:'#7a5cd6',o:3},{n:'Mắt mèo',w:6,c:'#d98a00',o:6},{n:'Mắt lục bảo',w:3,c:'#0f9d58',o:8},{n:'Mắt thiên hà',w:1.5,c:'#5b2fa8',o:10}];
const EO=EYE.map((e,i)=>i).sort((a,b)=>EYE[a].o-EYE[b].o),Z12=()=>Array(12).fill(0),isGem=v=>v===5||v===6||v===7||v===10,luxE=v=>v>=0&&EYE[v].o>=7;
let EYEV=0;const shp=new THREE.RingGeometry(.001,1,40,3);
Khuon.prototype.sh=function(x,y,r,fn,col,l){const c=new V3(x,y,Math.sqrt(Math.max(0,1-x*x-y*y))),u=new V3(0,1,0).cross(c).normalize(),w=c.clone().cross(u),P=shp.attributes.position,o=this.p.length/3,q=new THREE.Color(col),v=new V3();
  for(let k=0;k<P.count;k++){const X=P.getX(k),Y=P.getY(k),R=Math.hypot(X,Y),[e,f]=fn(Math.atan2(X,Y));v.copy(c).addScaledVector(u,e*R*r).addScaledVector(w,f*R*r).normalize();this.n.push(v.x,v.y,v.z);v.multiplyScalar(1+.009*l);this.p.push(v.x,v.y,v.z);this.c.push(q.r,q.g,q.b)}
  for(const k of shp.index.array)this.i.push(k+o)};
Khuon.prototype.ln=function(pts,w,col,l){const c=new THREE.CatmullRomCurve3(pts.map(([x,y])=>new V3(x,y,Math.sqrt(Math.max(0,1-x*x-y*y))).multiplyScalar(l)));this.add(new THREE.TubeGeometry(c,40,w,6),new THREE.Matrix4(),col)};
const STAR=a=>{const k=Math.abs(((a/TAU*5)%1+1.5)%1-.5)*2,r=1-k*.55;return[Math.sin(a)*r,Math.cos(a)*r]},HEART=a=>[Math.pow(Math.sin(a),3)*1.0,(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/16];
const mat_=(b,e,m,c='#ff9d8c',L=[[-.35,0,1],[.35,0,1]],my=0)=>{ // nét mặt: e kiểu mắt gốc, m kiểu miệng, L vị trí từng mắt
  const v=EYEV;b.ey=L;
  for(const[x,y,z]of L){const g=(dx,dy,r,l=3.4)=>b.d(x+dx*z,y+dy*z,r*z,r*z,'#fff',0,l);
    if(v===-1||(v===0&&e===3))b.line([[x-.13*z,y+.03],[x,y-.06],[x+.13*z,y+.03]],.026,D);
    else if(v===0){if(e===1||(e===2&&x>0))b.line([[x-.12*z,y-.04],[x,y+.05],[x+.12*z,y-.04]],.026,D);else{b.d(x,y,.08*z,.096*z,D,0,2);g(-.02,.035,.028,3)}}
    else if(v===1){b.d(x,y,.2*z,.215*z,D,0,1.6);b.d(x,y,.175*z,.19*z,'#fff',0,2.3);const p=x?-Math.sign(x)*.085:.07;b.d(x+p*z,y-.03*z,.075*z,.085*z,D,0,3);g(p-.02,0,.024,3.7)}
    else if(v===2){b.d(x,y,.19*z,.21*z,'#1d3557',0,1.8);b.d(x,y-.07*z,.14*z,.12*z,'#4aa8e0',0,2.4);b.d(x,y-.11*z,.09*z,.06*z,'#a8e4ff',0,2.9);g(-.06,.08,.06);g(.07,.0,.03);b.s(x+(x<0?-1:1)*.13*z,y-.2*z,Math.sqrt(Math.max(.1,1-x*x-y*y))-.02,.055*z,.075*z,.05*z,'#8fdcff')}
    else if(v===3){b.d(x,y,.2*z,.21*z,'#4a2a6a',0,1.8);b.sh(x,y,.17*z,STAR,'#ffd53b',2.6);g(-.05,.06,.026,3.3)}
    else if(v===4){b.sh(x,y,.21*z,HEART,'#8f1230',1.7);b.sh(x,y,.175*z,HEART,'#ff3f6c',2.5);g(-.07,.07,.036,3.2)}
    else if(v===8){b.d(x,y,.2*z,.21*z,D,0,1.6);b.d(x,y,.178*z,.188*z,'#fff',0,2.3);const p=[],sg=x<0?-1:1;for(let i=0;i<34;i++){const a=i*.42*sg,q=(.012+i*.0046)*z;p.push([x+Math.cos(a)*q,y+Math.sin(a)*q])}b.ln(p,.014*z,'#7a5cd6',1.026)}
    else if(v===9){b.d(x,y,.2*z,.205*z,'#4a2c10',0,1.7);b.d(x,y,.175*z,.18*z,'#ffc21f',0,2.3);b.d(x,y-.05*z,.13*z,.1*z,'#ffe27a',0,2.7);b.d(x,y,.036*z,.15*z,D,0,3.2);g(-.07,.08,.034,3.6)}
    else if(v===11){b.d(x,y,.21*z,.22*z,'#2a1660',0,1.7);b.d(x+.05*z,y+.04*z,.13*z,.09*z,'#b04fd8',.6,2.3);b.d(x-.05*z,y-.06*z,.12*z,.07*z,'#3f8fe8',.6,2.6);for(const[p,q,w]of[[-.1,.09,.026],[.09,-.09,.02],[.02,.02,.032],[-.12,-.05,.016],[.11,.1,.016],[-.01,-.14,.018]])g(p,q,w,3.4)}
    else b.d(x,y,.205*z,.205*z,v===5||v===10?'#ffcf45':v===6?'#2f6f9f':'#4a2380',0,1.8)}
  if(m===1)b.d(0,-.27+my,.06,.07,'#e0607a',0,2);else if(m===2)b.smile(-.24+my,0,.1);
  else if(m===3){b.d(0,-.36+my,.24,.12,'#5a1830',0,2);b.d(0,-.42+my,.13,.05,'#ff7d92',0,2.6);for(const s of[-1,1])b.d(s*.13,-.3+my,.045,.06,'#fff',0,3)}
  else b.line([[-.11,-.22+my],[0,-.3+my],[.11,-.22+my]],.02,D);b.d2(.6,-.22,.14,.09,c)};
/* dáng: bẻ cong cả con sau khi nặn */
const SH={bau:v=>v.set(v.x*1.12,v.y*.88,v.z*1.08),trung:v=>{const k=1-.13*v.y;return v.set(v.x*k*.97,v.y*1.12,v.z*k*.97)},cu:v=>{const k=clamp(1+.2*v.y,.75,1.2);return v.set(v.x*k*.95,v.y*1.08,v.z*k*.95)},tam:v=>{const k=clamp(1-.34*v.y,.62,1.36);return v.set(v.x*k,v.y*.98,v.z*(.4+k*.55))},
  hop:v=>{const l=v.length()||1,a=v.x/l,b=v.y/l,c=v.z/l;return v.multiplyScalar(.9*Math.pow(a**4+b**4+c**4,-.25)*.98)},ma:v=>{const k=v.y<0?1+.16*-v.y:1;return v.set(v.x*k*.95,v.y*1.1,v.z*k*.95)}};
const cap=(b,c,y=.36)=>b.s(0,y,-.2,1.05,.87,.96,c);
const BOX=[
{n:'Tiệm Kẹo',lk:1,d:'Mấy bé ngọt xỉu từ tiệm kẹo đầu ngõ',c:'#ff7fa8',c2:'#ffe3ee',need:[3,0,0,0,0],v:2,f:[
 {n:'Bé Kẹo Mút',f(b){b.body(SK[0]);cap(b,'#ff6f9c');b.s(0,1.42,0,.36,.36,.1,'#fff');b.t(0,1.42,.06,.25,.05,'#ff4f86');b.t(0,1.42,.08,.1,.05,'#ff4f86');mat_(b,0,0)}},
 {n:'Bé Kẹo Bông',sh:'bau',f(b){b.body(SK[1]);for(let i=0;i<13;i++){const a=i*2.4,r=.35+i*.05;b.s(Math.sin(a)*r,1.12-i*.055,Math.cos(a)*r*.8-.22,.42,.36,.42,i%2?'#ffc0de':'#bfe4ff')}mat_(b,1,1)}},
 {n:'Bé Donut',sh:'bau',f(b){b.body(SK[3]);b.t(0,.86,-.05,.6,.3,'#d99a5b',1.57);b.t(0,.93,-.05,.6,.28,'#ff8fb7',1.57);for(let i=0;i<14;i++){const a=i/14*TAU;b.s(Math.sin(a)*(.5+(i%3)*.1),1.2,Math.cos(a)*(.5+(i%3)*.1)-.05,.07,.03,.03,['#fff','#ffd23b','#4bb8e8','#6ccb5f'][i%4],0,i)}mat_(b,2,0)}},
 {n:'Bé Kem Cầu Vồng',sh:'cu',f(b){b.body(SK[1]);cap(b,'#fff0b8',.3);b.s(0,.98,0,.6,.42,.6,'#ff9dbd');b.s(0,1.38,0,.46,.36,.46,'#9fe3c8');b.s(0,1.72,0,.32,.28,.32,'#a9d4ff');b.s(0,2.0,0,.1,.1,.1,'#e8304f');for(let i=0;i<9;i++)b.s(Math.sin(i*2.1)*.5,1.02+(i%3)*.22,Math.cos(i*2.1)*.5,.05,.05,.05,'#ffd23b');mat_(b,1,1)}}]},
{n:'Vườn Rau Củ',lk:1,d:'Hái ở vườn nhà nội, còn dính sương',c:'#5fb85a',c2:'#e9f8d6',need:[5,0,0,0,0],v:4,f:[
 {n:'Bé Cà Rốt',sh:'cu',f(b){b.body(SK[0]);cap(b,'#ff8a2b');for(const[x,y,r]of[[-.3,1.35,.45],[0,1.5,0],[.3,1.35,-.45]])b.s(x,y,-.1,.11,.36,.11,'#4fae49',r);b.line([[-.3,.72],[-.05,.68]],.02,'#d9641a',.86);mat_(b,1,0)}},
 {n:'Bé Nấm',sh:'ma',f(b){b.body('#fff1de');b.s(0,.66,0,1.3,.66,1.3,'#e8384f');for(const[x,y,z,r]of[[0,1.24,.4,.2],[-.65,.98,.7,.2],[.68,1.0,.62,.17],[.1,.82,1.18,.13],[-1.05,.8,.1,.16],[1.08,.78,0,.16]])b.s(x,y,z,r,r*.6,r,'#fff');mat_(b,0,1)}},
 {n:'Bé Bí Ngô',sh:'bau',f(b){b.body(SK[2]);for(let i=0;i<9;i++){const a=Math.PI*.5+(i-4)*.42+Math.PI;b.s(Math.cos(a)*.52,.42,Math.sin(a)*.5-.12,.42,.72,.42,i%2?'#ff9a2e':'#f58220')}b.s(0,.72,.0,.75,.5,.7,'#ff9a2e');b.s(.04,1.32,-.05,.1,.22,.1,'#4c7f36',-.2);mat_(b,2,0)}},
 {n:'Bé Sen',sh:'trung',f(b){b.body(SK[1]);for(let r=0;r<2;r++)for(let i=0;i<9;i++){const a=(i+r*.5)/9*TAU,R=.72-r*.28;b.s(Math.sin(a)*R,.88+r*.3,Math.cos(a)*R-.05,.2,.42,.12,r?'#ffc4dc':'#ff8fbb',-Math.sin(a)*.6,Math.cos(a)*.6)}b.s(0,1.12,-.05,.24,.16,.24,'#ffd84d');mat_(b,3,0)}}]},
{n:'Bữa Sáng',d:'Ăn sáng chưa? Ăn đỡ mấy bé này nè',c:'#e8873a',c2:'#fff0d2',lk:1,need:[4,0,0,0,0],v:3,f:[
 {n:'Bé Ốp La',f(b){b.body('#ffcb2e');b.s(0,-.05,-.42,1.42,1.3,.3,'#fffdf6');for(const[x,y,q]of[[-1.0,.7,.55],[1.05,.55,.5],[.8,-.95,.55],[-.9,-.85,.5],[.1,1.1,.45]])b.s(x,y,-.42,q,q*.9,.28,'#fffdf6');mat_(b,0,0)}},
 {n:'Bé Bánh Mì',sh:'hop',f(b){b.body('#f6d49c');b.s(0,0,-.16,1.06,1.06,.95,'#c9853f');b.s2(.5,.72,-.05,.6,.46,.88,'#c9853f');b.q(.1,1.2,.15,.55,.16,.5,'#ffe37a');mat_(b,1,1)}},
 {n:'Bé Cơm Nắm',sh:'tam',f(b){b.body('#fffdf4');b.d(0,-.72,.62,.42,'#22382d',0,1.5);b.s(0,1.0,.1,.17,.12,.17,'#f2647c');for(let i=0;i<16;i++){const a=i*2.4,y=.95-i*.075,q=Math.sqrt(Math.max(0,1-y*y));b.s(Math.sin(a)*q,y,Math.cos(a)*q,.07,.05,.05,'#fff',a)}mat_(b,2,2)}},
 {n:'Bé Bao Kim Sa',sh:'bau',f(b){b.body('#fff8ea');for(let i=0;i<10;i++){const a=i/10*TAU;b.s(Math.sin(a)*.4,.93,Math.cos(a)*.4,.13,.1,.34,'#fff2da',0,0)}b.s(0,1.02,0,.24,.16,.24,'#ffae1f');b.s(.28,.92,.32,.14,.24,.1,'#ffae1f',0,-.6);b.s(-.12,.86,.46,.11,.3,.09,'#ffae1f',0,-.6);b.s2(.75,1.2,0,.1,.24,.08,'#fff',.4);mat_(b,1,1)}}]},
{n:'Quán Việt Nam',lk:1.2,d:'Đậm vị quê nhà, đói bụng ráng chịu',c:'#e0452f',c2:'#ffe9b8',need:[4,1,0,0,0],v:4,f:[
 {n:'Bé Nón Lá',f(b){b.body(SK[2]);b.s(0,.42,-.25,1.03,.74,.92,'#2b2028');b.k(0,1.02,0,1.35,.8,'#f0dba6');b.t(0,.63,0,1.33,.035,'#c9a85e',1.57);b.t(0,.95,0,.8,.02,'#d9bd78',1.57);b.t(0,1.16,0,.45,.02,'#d9bd78',1.57);mat_(b,1,0)}},
 {n:'Bé Bánh Chưng',sh:'hop',f(b){b.body(SK[0]);b.q(0,1.05,0,1.15,.55,1.1,'#4a8f3c');b.q(0,1.05,0,.12,.58,1.13,'#f3e3a8');b.q(0,1.05,0,1.18,.58,.12,'#f3e3a8');b.s(.0,1.38,0,.14,.08,.14,'#e8304f');mat_(b,0,2)}},
 {n:'Bé Trà Sữa',sh:'cu',f(b){b.body(SK[1]);b.y(0,1.05,-.05,.78,.6,.8,'#e8bd8c');b.y(0,1.5,-.05,.84,.84,.1,'#fff');b.y(.2,1.85,-.05,.09,.09,.85,'#f2476a',-.15);for(let i=0;i<9;i++)b.s(Math.sin(i*.72-2.9)*.66,.82+(i%2)*.14,Math.cos(i*.72-2.9)*-.66-.05,.1,.1,.1,'#4a2a20');mat_(b,2,1)}},
 {n:'Bé Phở',sh:'bau',f(b){b.body(SK[3]);b.s(0,.95,0,1.02,.5,1.0,'#fff');b.t(0,1.1,0,.97,.06,'#2f6fc4',1.57);b.y(0,1.13,0,.94,.94,.06,'#f0b45c');for(let i=0;i<6;i++)b.t(rnd(-.35,.35),1.18,rnd(-.3,.3),.3,.045,'#fff6df',1.57);b.s(0,1.2,0,.82,.3,.8,'#ffeec2');b.s(-.32,1.42,.42,.32,.09,.2,'#b8604a',.25,.5);b.s(.34,1.4,.42,.3,.09,.2,'#a9523d',-.25,.5);b.y(.5,1.75,-.1,.035,.05,1.1,'#8a4a2a',-.45);b.y(.68,1.7,-.1,.035,.05,1.1,'#8a4a2a',-.55);for(let i=0;i<8;i++)b.s(Math.sin(i*2)*.5,1.42,Math.cos(i*2)*.45,.09,.05,.09,'#55b34f');mat_(b,1,1)}}]},
{n:'Đại Dương',lk:1.4,d:'Lặn một hơi là gặp cả đám',c:'#1c9fc9',c2:'#d6f6ff',need:[4,3,0,0,0],v:5,f:[
 {n:'Bé Sứa',sh:'ma',f(b){b.body(SK[1]);b.s(0,.62,-.08,1.16,.72,1.08,'#b8a4f5');for(let i=0;i<9;i++){const a=(i-4)*.42+Math.PI;b.s(Math.sin(a)*1.02,-.1-(i%2)*.15,Math.cos(a)*.95-.05,.1,.6,.1,i%2?'#d8caff':'#ff9fd0')}b.s(-.4,1.12,.5,.16,.09,.12,'#efe7ff',.4);mat_(b,3,1)}},
 {n:'Bé Vỏ Sò',f(b){b.body(SK[0]);for(let i=0;i<9;i++){const a=(i-4)*.36;b.s(Math.sin(a)*.82,.35+Math.cos(a)*.82,-.32,.2,.5,.2,i%2?'#ffd0c2':'#ff9f93',-a)}b.s(0,.4,-.3,.95,.8,.75,'#ffb7a8');b.s(.62,.72,.5,.13,.13,.13,'#fff');mat_(b,1,0)}},
 {n:'Bé Thuyền Trưởng',sh:'trung',f(b){b.body(SK[2]);b.s(0,.42,-.28,1.02,.7,.9,'#6b3d24');b.y(0,.92,0,.86,.78,.24,'#1d3f73');b.s(0,1.12,0,1.0,.24,.95,'#fff');b.s(0,.8,.72,.6,.07,.32,'#142c52',0,.25);b.t(0,1.0,.86,.1,.035,'#ffd23b');b.k(0,.98,.88,.05,.26,'#ffd23b');mat_(b,2,0)}},
 {n:'Bé Ngọc Trai',f(b){b.body('#fff3f0');b.s(0,.42,-.25,1.05,.78,.93,'#7fd8d4');for(let i=0;i<9;i++){const a=(i-4)*.33;b.s(Math.sin(a)*.9,.62+Math.cos(a)*.34,.35*Math.cos(a)+.05,i===4?.22:.13,i===4?.22:.13,.14,i===4?'#ffe4f1':'#fff')}b.k(0,1.4,.2,.14,.4,'#ffd23b');b.s2(1.0,-.15,.1,.1,.1,.1,'#fff');mat_(b,1,1,'#ffa5c4')}}]},
{n:'Quái Vật Nhí',d:'Hù! Mà sao dễ thương quá vậy',c:'#7d57cf',c2:'#ece2ff',lk:1.5,need:[2,3,1,0,0],v:5,f:[
 {n:'Bé Một Mắt',sh:'trung',f(b){b.body('#7ecb52');b.k2(.45,1.02,0,.16,.45,'#fff0c4',-.45);b.d(-.5,.6,.13,.1,'#5fae38');b.d(.62,.45,.09,.08,'#5fae38');b.d(-.7,-.5,.12,.1,'#5fae38');mat_(b,0,3,'#ff9d8c',[[0,.16,1.75]],-.12)}},
 {n:'Bé Ba Mắt',sh:'bau',f(b){b.body('#ff8a45');for(const[x,h]of[[-.55,.5],[0,.72],[.55,.5]]){b.y(x,.95+h*.35,0,.05,.05,h,'#e06a28',-x*.7);b.s(x*1.35,1.05+h*.72,0,.13,.13,.13,'#ffe27a')}b.s2(1.05,-.05,0,.2,.32,.16,'#ff8a45',.5);mat_(b,0,3,'#ff6a4a',[[-.45,.02,.95],[0,.36,1.05],[.45,.02,.95]],.02)}},
 {n:'Bé Xù',f(b){b.body('#8d68e2');for(let i=0;i<70;i++){const y=1-(i+.5)/70*1.95,q=Math.sqrt(Math.max(0,1-y*y)),a=i*2.4,x=Math.cos(a)*q,z=Math.sin(a)*q;if(z>.62&&y<.55&&y>-.65)continue;b.add(cone,new THREE.Matrix4().compose(new V3(x,y,z).multiplyScalar(1.05),new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),new V3(x,y-.35,z).normalize()),new V3(.19,.42,.19)),i%3?'#8d68e2':'#a98af2')}b.k2(.4,1.2,.1,.12,.4,'#ffd86b',-.3);mat_(b,0,3,'#ff8fd0')}},
 {n:'Bé Ma Đêm',sh:'ma',f(b){b.body('#dfe6ff');for(let i=0;i<9;i++){const a=i/9*TAU;b.s(Math.sin(a)*.72,-.86,Math.cos(a)*.72,.27,.3,.27,'#dfe6ff')}b.s2(1.05,-.05,.15,.24,.16,.16,'#dfe6ff',.6);b.s(0,1.25,0,.2,.34,.2,'#66d9ff');b.s(0,1.2,.06,.11,.2,.16,'#eafaff');b.s2(.42,1.08,0,.1,.18,.1,'#8f9cff',-.4);mat_(b,3,1,'#ff9fd8')}}]},
{n:'Vũ Trụ',lk:1.7,d:'Rớt xuống từ một ngôi sao băng',c:'#4a4fb0',c2:'#dfe2ff',need:[3,4,1,0,0],v:6,f:[
 {n:'Bé Phi Hành Gia',f(b){b.body(SK[0]);b.s(0,.16,-.3,1.16,1.12,.98,'#f4f7fb');b.t(0,.02,.42,.96,.13,'#cdd6e2');b.s2(1.12,0,.1,.16,.26,.26,'#ff7a45');b.y(.5,1.36,-.1,.03,.03,.45,'#8d97a5');b.s(.5,1.62,-.1,.09,.09,.09,'#ff4d5e');mat_(b,0,1)}},
 {n:'Bé Sao Thổ',sh:'bau',f(b){b.body('#ffd9a0');b.s(0,.4,-.2,1.05,.84,.95,'#f0a04b');b.d(-.3,.78,.2,.06,'#ffd08a');b.t(0,.5,-.05,1.4,.09,'#b98cf0',1.32,.15);b.t(0,.5,-.05,1.2,.05,'#e3ccff',1.32,.15);mat_(b,1,0)}},
 {n:'Bé Trăng',f(b){b.body('#fff0c9');for(let i=0;i<15;i++){const a=-.5+i*.19;b.s(Math.cos(a+.5)*1.0,Math.sin(a+.5)*1.0+.1,-.2,.1+Math.sin(i/14*Math.PI)*.26,.1+Math.sin(i/14*Math.PI)*.26,.3,'#ffd84d')}b.k(-.95,.95,-.1,.1,.24,'#fff6b8');mat_(b,3,0)}},
 {n:'Bé Ngân Hà',f(b){b.body('#ffe0ee');cap(b,'#37307f',.32);for(let i=0;i<22;i++){const a=i*2.4,y=.35+(i/22)*.8,r=Math.sqrt(Math.max(.05,1.05-(y-.32)*(y-.32)*1.35));b.s(Math.sin(a)*r,y,Math.cos(a)*r*.92-.2,.05,.05,.05,['#fff','#ffd84d','#ff8fd0','#7fe6ff'][i%4])}b.t(0,1.25,-.1,.55,.05,'#ff8fd0',1.3);b.t(0,1.25,-.1,.42,.05,'#7fe6ff',1.3);b.s(0,1.3,-.1,.2,.2,.2,'#ffe27a');mat_(b,2,1,'#ff8fd0')}}]},
{n:'Xứ Cổ Tích',lk:2.3,d:'Chỉ dành cho dân săn thú thứ thiệt',c:'#d99a1c',c2:'#fff0c4',need:[4,4,2,0,1],v:8,f:[
 {n:'Bé Hoàng Tử',sh:'trung',f(b){b.body(SK[1]);b.s(0,.42,-.28,1.03,.72,.9,'#e8b04a');b.y(0,.98,0,.62,.6,.22,'#ffc62e');for(let i=0;i<7;i++){const a=i/7*TAU;b.k(Math.sin(a)*.58,1.24,Math.cos(a)*.58,.13,.36,'#ffc62e');b.s(Math.sin(a)*.58,1.44,Math.cos(a)*.58,.06,.06,.06,'#f2476a')}b.s(0,.98,.62,.09,.09,.05,'#2f8fe0');mat_(b,0,0)}},
 {n:'Bé Phù Thuỷ',sh:'tam',f(b){b.body(SK[0]);b.s(0,.42,-.3,1.04,.75,.9,'#ff9a3d');b.y(0,.78,0,1.3,1.36,.08,'#5a3a8f');b.k(0,1.35,0,.72,1.15,'#5a3a8f',-.12);b.y(0,.9,0,.7,.74,.16,'#6ccb5f');b.q(0,.9,.72,.24,.2,.06,'#ffc62e');mat_(b,2,2)}},
 {n:'Bé Hiệp Sĩ',sh:'hop',f(b){b.body(SK[2]);b.s(0,.26,-.22,1.1,1.02,.98,'#b9c4d2');b.s(0,.62,.4,.86,.2,.62,'#dfe6ef',0,-.25);for(let i=0;i<7;i++)b.s(0,1.3-i*.07+(i<2?0:.02),.25-i*.2,.12,.26,.18,'#e8304f');b.s2(1.02,.3,.1,.14,.14,.14,'#ffc62e');mat_(b,0,0)}},
 {n:'Bé Tiên Ánh Sáng',f(b){b.body('#fff0e2');b.s(0,.42,-.27,1.04,.75,.92,'#ffe48a');b.s2(.95,-.35,-.05,.3,.5,.3,'#ffe48a');b.t(0,1.45,0,.48,.06,'#ffd23b',1.45);b.s2(1.35,.45,-.35,.5,.24,.08,'#e3f6ff',.6);b.s2(1.3,.02,-.35,.36,.18,.08,'#ffdff0',-.3);for(let i=0;i<5;i++)b.s((i-2)*.32,.98-Math.abs(i-2)*.08,.35,.1,.1,.08,i%2?'#ff9fc4':'#fff');mat_(b,1,1,'#ffa5b5')}}]}
];
/* ================= Kệ 2: thêm 8 bộ ================= */
const RG=(b,n,f)=>{for(let i=0;i<n;i++)f(i,i/n*TAU)};
BOX.push(
{n:'Giáng Sinh',d:'Chuông ngân leng keng, quà tới rồi nè',c:'#c8323f',c2:'#e6f6e4',lk:1.1,need:[3,1,0,0,0],v:3,f:[
 {n:'Bé Cây Thông',sh:'tam',f(b){b.body('#3f9e57');for(const[y,R,h]of[[.62,.98,.6],[1.0,.74,.55],[1.35,.5,.5]])b.k(0,y,0,R,h,y>.9?'#4fb368':'#46a85f');RG(b,11,(i,a)=>b.s(Math.sin(a)*(i%2?.86:.64),i%2?.42:.8,Math.cos(a)*(i%2?.86:.64),.09,.09,.09,['#ff5a6e','#ffd54a','#7fd0ff'][i%3]));RG(b,5,(i,a)=>b.k(Math.sin(a)*.12,1.72+Math.cos(a)*.12,0,.08,.2,'#ffd54a',-a,0,.7));mat_(b,0,1)}},
 {n:'Bé Người Tuyết',sh:'bau',f(b){b.body('#fbfdff');b.y(0,1.0,0,.62,.62,.09,'#2f3550');b.y(0,1.25,0,.42,.46,.5,'#2f3550');b.y(0,1.1,0,.475,.475,.12,'#e8405a');b.k(0,-.1,1.2,.09,.42,'#ff8f2e',0,1.57);b.t(0,-.78,.05,.72,.13,'#e8405a',1.57);mat_(b,0,0)}},
 {n:'Bé Bánh Gừng',sh:'bau',f(b){b.body('#c98549');b.line([[-.75,.5],[-.45,.66],[-.2,.55],[0,.7],[.2,.55],[.45,.66],[.75,.5]],.04,'#fff');b.line([[-.6,-.62],[-.3,-.74],[0,-.66],[.3,-.74],[.6,-.62]],.035,'#fff');b.s(.55,.92,.15,.2,.13,.09,'#e8405a',.5);b.s(.9,.75,.12,.2,.13,.09,'#e8405a',-.5);b.s(.73,.84,.2,.08,.08,.08,'#ffd54a');mat_(b,1,0,'#ff8f8f')}},
 {n:'Bé Ông Già Noel',f(b){b.body('#ffdcc4');b.s(0,.45,-.14,1.05,.8,.95,'#e23b4e');b.k(.12,1.3,0,.62,.95,'#e23b4e',-.35);b.s(.5,1.68,0,.2,.2,.2,'#fff');RG(b,16,(i,a)=>b.s(Math.sin(a)*.96,.5,Math.cos(a)*.93,.21,.17,.21,'#fff'));for(let i=0;i<9;i++){const a=(i-4)*.33;b.s(Math.sin(a)*.86,-.5-Math.cos(a)*.24,Math.cos(a)*.72,.24,.27,.22,'#fff')}b.s2(.2,-.24,.98,.2,.09,.08,'#fff',-.25);mat_(b,1,0)}}]},
{n:'Bánh Ngọt',d:'Mỗi bé một lớp kem, ngắm thôi đừng ăn',c:'#f08bb0',c2:'#fff3dc',lk:1,need:[4,0,0,0,0],v:3,f:[
 {n:'Bé Cupcake',sh:'cu',f(b){b.body('#ffe1c4');RG(b,18,(i,a)=>b.s(Math.sin(a)*.72,-.62,Math.cos(a)*.72,.13,.3,.13,i%2?'#ff8fb5':'#ffc4d8'));for(const[y,R]of[[.72,.72],[.98,.52],[1.2,.32]])b.t(0,y,0,R,.24,'#fff3f7',1.57);b.s(0,1.38,0,.2,.2,.2,'#fff3f7');b.s(0,1.6,0,.15,.15,.15,'#e8304f');RG(b,9,(i,a)=>b.s(Math.sin(a)*.72,.95,Math.cos(a)*.72,.07,.03,.03,['#ffd23b','#6ccb5f','#7fb8ff'][i%3],a));mat_(b,0,1)}},
 {n:'Bé Macaron',sh:'bau',f(b){b.body('#b9e6cf');b.s(0,.42,0,1.05,.72,1.03,'#9fdcc0');b.t(0,-.52,0,.8,.13,'#fff6ea',1.57);b.s(0,-.72,0,.86,.34,.84,'#9fdcc0');b.s(.32,.96,.3,.13,.09,.13,'#ff8fb5');mat_(b,1,0)}},
 {n:'Bé Tiramisu',sh:'hop',f(b){b.body('#fff1d8');b.q(0,.92,0,1.5,.3,1.45,'#7a4a2c');b.q(0,1.08,0,1.46,.08,1.4,'#5c3520');b.q(0,-.8,0,1.42,.2,1.4,'#c08552');RG(b,3,(i,a)=>b.s((i-1)*.45,1.2,.25,.17,.1,.12,'#3b2015',.3));b.s(.1,1.28,-.3,.24,.2,.24,'#fffaf0');mat_(b,2,2)}},
 {n:'Bé Bánh Sinh Nhật',sh:'bau',f(b){b.body('#ffe6ef');b.y(0,.9,0,.86,.86,.44,'#ff9ec2');RG(b,12,(i,a)=>b.s(Math.sin(a)*.84,.98,Math.cos(a)*.84,.17,.21,.13,'#fff'));b.y(0,1.28,0,.55,.55,.36,'#fff');RG(b,5,(i,a)=>{b.y(Math.sin(a)*.34,1.62,Math.cos(a)*.34,.045,.045,.36,['#7fd0ff','#ffd54a','#9be08a','#c79bff','#ff8f8f'][i]);b.s(Math.sin(a)*.34,1.88,Math.cos(a)*.34,.05,.1,.05,'#ffb52e')});mat_(b,1,1)}}]},
{n:'Trái Cây Mọng',d:'Mát lạnh, bóc vỏ ra là thấy cười',c:'#ff7f50',c2:'#fff7cf',lk:1.1,need:[5,1,0,0,0],v:4,f:[
 {n:'Bé Dưa Hấu',f(b){b.body('#ff6f7d');b.s(0,-.12,-.16,1.08,1.05,1.0,'#4fae57');b.t(0,0,.18,1.0,.09,'#e9ffd2');for(let i=0;i<6;i++){const a=.55+i*.4;b.s(Math.cos(a)*.72,Math.sin(a)*.72,.7,.045,.07,.03,'#3a1a22',a)}mat_(b,1,0)}},
 {n:'Bé Trái Thơm',sh:'trung',f(b){b.body('#ffc93c');for(let i=0;i<40;i++){const y=1-(i+.5)/40*1.9,q=Math.sqrt(1-y*y),a=i*2.4,x=Math.cos(a)*q,z=Math.sin(a)*q;if(z>.45&&y<.5&&y>-.6)continue;b.s(x,y,z,.13,.13,.13,'#f0a51e')}RG(b,7,(i,a)=>b.k(Math.sin(a)*.24,1.32,Math.cos(a)*.24,.13,.75,'#4fae57',-Math.sin(a)*.6,Math.cos(a)*.6));b.k(0,1.5,0,.14,.85,'#6cc56a');mat_(b,0,0)}},
 {n:'Bé Đào',f(b){b.body('#ffc0a8');b.d(-.62,.2,.45,.6,'#ff9d92',0,.6);b.d(.62,.2,.45,.6,'#ff9d92',0,.6);b.line([[0,.98],[-.03,.72],[.02,.5]],.022,'#f0807a');b.y(0,1.12,0,.05,.05,.3,'#8a5a38');b.s(.28,1.18,0,.32,.05,.16,'#5fb85a',.3);mat_(b,3,1)}},
 {n:'Bé Sầu Riêng',sh:'bau',f(b){b.body('#fff0a8');for(let i=0;i<120;i++){const y=1-(i+.5)/120*2,q=Math.sqrt(Math.max(0,1-y*y)),a=i*2.4,x=Math.cos(a)*q,z=Math.sin(a)*q;if(z>.5&&y<.6&&y>-.62&&Math.abs(x)<.78)continue;b.add(cone,new THREE.Matrix4().compose(new V3(x,y,z).multiplyScalar(1.06),new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),new V3(x,y,z)),new V3(.17,.3,.17)),i%3?'#8fae3c':'#a9c650')}b.y(0,1.25,0,.09,.12,.4,'#7a5a34');mat_(b,1,1)}}]},
{n:'Vườn Côn Trùng',d:'Vo ve vo ve, ai chích ai đâu',c:'#8fbf3a',c2:'#fdf7c8',lk:1.3,need:[4,2,0,0,0],v:5,f:[
 {n:'Bé Ong',sh:'bau',f(b){b.body('#ffcf33');b.t(0,0,-.35,.95,.12,'#4a2f20');b.t(0,0,-.72,.68,.12,'#4a2f20');for(const s of[-1,1]){b.y(s*.3,1.12,.25,.03,.03,.4,'#4a2f20',-s*.4);b.s(s*.4,1.34,.25,.09,.09,.09,'#4a2f20')}b.s2(.75,1.02,-.35,.5,.3,.07,'#e4f6ff',.7);mat_(b,0,0)}},
 {n:'Bé Bọ Rùa',f(b){b.body('#3b2a30');b.d(0,-.08,.72,.62,'#ffe3cd',0,1);b.s(0,.34,-.3,1.08,.92,.95,'#e8384f');for(const[x,y,z]of[[-.55,1.0,.05],[.55,1.0,.05],[0,1.22,-.1],[-.9,.6,-.1],[.9,.6,-.1]])b.s(x,y,z,.16,.14,.16,'#3b2a30');for(const s of[-1,1]){b.y(s*.35,1.2,.45,.028,.028,.34,'#3b2a30',-s*.5);b.s(s*.45,1.37,.45,.08,.08,.08,'#e8384f')}mat_(b,2,1)}},
 {n:'Bé Bướm',f(b){b.body('#ffe0ee');b.s2(1.12,.45,-.3,.66,.62,.08,'#8f7bf0',.35);b.s2(1.2,.5,-.23,.36,.34,.06,'#ffd0f0',.35);b.s2(1.02,-.42,-.3,.44,.42,.08,'#ff9ecb',-.3);for(const s of[-1,1])b.t(s*.32,1.18,.1,.16,.035,'#8f7bf0');mat_(b,1,0)}},
 {n:'Bé Đom Đóm',sh:'trung',f(b){b.body('#4a5d8f');b.s(0,-.45,-.1,.98,.72,.98,'#e8ff8a');b.d(0,.12,.68,.5,'#ffe3cd',0,1.6);b.s2(.85,.75,-.4,.52,.26,.07,'#d6f2ff',.8);for(const s of[-1,1]){b.y(s*.28,1.12,.3,.028,.028,.36,'#4a5d8f',-s*.35);b.s(s*.36,1.32,.3,.1,.1,.1,'#e8ff8a')}mat_(b,1,1,'#ff9d8c',undefined,.04)}}]},
{n:'Thời Tiết',d:'Sáng nắng chiều mưa, lúc nào cũng cưng',c:'#5aaee8',c2:'#fff6c9',lk:1.4,need:[3,3,0,0,0],v:5,f:[
 {n:'Bé Mặt Trời',f(b){b.body('#ffc52e');RG(b,12,(i,a)=>b.k(Math.sin(a)*1.22,Math.cos(a)*1.22,-.15,.2,i%2?.5:.34,i%2?'#ff9a2e':'#ffb52e',-a,0,.6));mat_(b,1,0,'#ff8a5a')}},
 {n:'Bé Mây Mưa',sh:'bau',f(b){b.body('#c9dcf2');for(const[x,y,z,r]of[[-.75,.35,-.1,.52],[.75,.35,-.1,.52],[0,.75,-.1,.62],[-.42,.68,.12,.42],[.42,.68,.12,.42],[-.85,-.2,-.15,.42],[.85,-.2,-.15,.42]])b.s(x,y,z,r,r*.9,r*.9,'#dbe9f8');for(const[x,y]of[[-.6,-1.12],[0,-1.25],[.6,-1.12]]){b.s(x,y,.1,.1,.15,.1,'#4aa8e8');b.k(x,y+.18,.1,.08,.18,'#4aa8e8')}mat_(b,3,1)}},
 {n:'Bé Gió Lốc',sh:'cu',f(b){b.body('#bfeee6');for(const[y,R,c]of[[.95,.62,'#8fdccf'],[.7,.88,'#a9e6db'],[-.55,.88,'#8fdccf'],[-.8,.64,'#a9e6db']])b.t(0,y,-.05,R,.1,c,1.45,y*.2);b.line([[-.2,.98],[.05,.9],[.15,.72]],.03,'#fff');b.s(.5,1.22,0,.2,.05,.1,'#6fbf5a',.5);mat_(b,0,1)}},
 {n:'Bé Cầu Vồng',f(b){b.body('#fff4fa');['#ff6b7f','#ffa94d','#ffe066','#7ad88f','#62b8f5'].forEach((c,i)=>{for(let k=0;k<15;k++){const a=(k-7)*.2,R=1.42-i*.12;b.s(Math.sin(a)*R,Math.cos(a)*R-.05,-.12,.13,.1,.13,c,-a)}});b.s2(1.32,-.2,-.05,.32,.24,.28,'#fff');b.s2(1.08,-.32,.1,.24,.2,.24,'#fff');mat_(b,1,0,'#ff9ecb')}}]},
{n:'Thể Thao',d:'Tròn sẵn rồi, chọi vô rổ là hợp',c:'#2f8f6b',c2:'#ffe9c4',lk:1.5,need:[2,3,1,0,0],v:5,f:[
 {n:'Bé Bóng Đá',f(b){b.body('#fff');for(const[x,y,k]of[[0,.72,1],[-.86,.1,1],[.86,.1,1],[-.5,-.78,1],[.5,-.78,1],[0,.2,-1],[-.6,.6,-1],[.6,.6,-1],[0,-.6,-1]])b.d(x,y,.24,.24,'#33303c',0,1,k);b.t(0,.5,0,.89,.09,'#e8405a',1.57);mat_(b,0,0)}},
 {n:'Bé Bóng Rổ',f(b){b.body('#f08a3c');b.t(0,0,0,1.0,.03,'#5a2c18',0,0);b.line([[-.3,.93],[0,.62],[.3,.93]],.028,'#5a2c18');b.line([[-.95,.25],[-.72,0],[-.95,-.25]],.028,'#5a2c18');b.line([[.95,.25],[.72,0],[.95,-.25]],.028,'#5a2c18');b.t(0,.48,0,.9,.1,'#fff',1.57);b.t(0,.48,0,.92,.05,'#3b7fe0',1.57);mat_(b,2,3,'#ff6a4a')}},
 {n:'Bé Tennis',f(b){b.body('#d4ec4a');b.line([[-.98,.15],[-.6,.55],[-.2,.72],[-.1,.98]],.035,'#fff');b.line([[.98,.15],[.6,.55],[.2,.72],[.1,.98]],.035,'#fff');b.s(0,.62,.4,.86,.12,.72,'#ff7fa8',0,-.3);b.s(0,.6,-.1,1.02,.5,.9,'#ff7fa8');mat_(b,1,0)}},
 {n:'Bé Cúp Vàng',sh:'cu',f(b){b.body('#ffc93c');b.t(0,.82,0,.72,.12,'#ffe48f',1.57);b.t(1.08,.18,0,.34,.09,'#ffb01e');b.t(-1.08,.18,0,.34,.09,'#ffb01e');b.y(0,-1.05,0,.3,.55,.3,'#ffb01e');b.y(0,-1.24,0,.6,.6,.14,'#6a3b22');RG(b,5,(i,a)=>b.k(Math.sin(a)*.17,1.3+Math.cos(a)*.17,0,.11,.26,'#fff',-a,0,.7));b.s(0,1.3,0,.15,.15,.1,'#fff');mat_(b,1,1,'#ff8a5a')}}]},
{n:'Khủng Long Con',d:'Mới nở sáng nay, gừ một cái cho sợ',c:'#3aa08a',c2:'#ffeccb',lk:1.9,need:[3,3,2,0,0],v:6,f:[
 {n:'Bé Ba Sừng',sh:'bau',f(b){b.body('#6fc3e8');b.s(0,.35,-.45,1.38,1.2,.3,'#4aa3cf');RG(b,9,(i)=>{const a=(i-4)*.36;b.k(Math.sin(a)*1.4,.35+Math.cos(a)*1.22,-.42,.13,.3,'#ffe6a8',-a)});b.k2(.42,.98,.52,.12,.55,'#fff4d6',-.15,.35);b.k(0,.02,1.12,.1,.34,'#fff4d6',0,1.1);mat_(b,0,0,'#ff9d8c',[[-.42,.05,1],[.42,.05,1]])}},
 {n:'Bé Bạo Chúa',sh:'cu',f(b){b.body('#7fcf6a');for(const z of[.35,0,-.35,-.68])b.k(0,1.02-Math.abs(z)*.3,z,.13,.32,'#ff9a4a',0,z,.7);b.d(0,-.62,.6,.4,'#e6f7c0');b.d2(.62,.55,.12,.09,'#5fb04c');b.s2(1.0,-.42,.4,.12,.2,.12,'#7fcf6a',.8);mat_(b,2,3)}},
 {n:'Bé Bay Bay',sh:'tam',f(b){b.body('#c69bf0');b.k(0,1.15,-.45,.2,.9,'#ff9ecb',0,-.8);b.k(0,-.14,1.15,.2,.5,'#ffc93c',0,1.57,.7);b.s2(1.2,.1,-.2,.62,.34,.07,'#a87be0',.45);b.s2(1.5,-.12,-.2,.3,.2,.06,'#e5cfff',.1);mat_(b,1,0,'#ff9ecb',undefined,-.16)}},
 {n:'Bé Trứng Nở',sh:'trung',f(b){b.body('#ffe08a');b.s(0,-.5,-.02,1.1,.72,1.08,'#fffaf0');RG(b,13,(i,a)=>b.k(Math.sin(a)*1.02,.1,Math.cos(a)*1.0,.2,.32,'#fffaf0'));for(const[x,y]of[[-.5,-.6],[.45,-.72],[.05,-.45]])b.s(x,y,Math.sqrt(1.1-x*x-(y+.5)*(y+.5)*2),.14,.12,.05,'#8fd3c8');b.s(0,.82,-.05,.72,.44,.72,'#fffaf0');RG(b,9,(i,a)=>b.k(Math.sin(a)*.66,.7,Math.cos(a)*.66-.05,.17,.28,'#fffaf0',Math.PI));mat_(b,1,1,'#ff9d6c',[[-.35,.34,.9],[.35,.34,.9]],.42)}}]},
{n:'Tết Rộn Ràng',d:'Bao lì xì, cành mai và tiếng trống lân',c:'#d62839',c2:'#ffe9a0',lk:2.4,need:[2,4,2,0,1],v:8,f:[
 {n:'Bé Lì Xì',sh:'hop',f(b){b.body('#e5344a');b.q(0,.8,.06,1.44,.42,1.42,'#c41f38');b.d(0,.62,.17,.17,'#ffd54a',0,3);b.d(0,.62,.09,.09,'#e5344a',0,4);b.q(.25,1.3,0,.9,.5,.06,'#8fd89a');b.q(-.15,1.25,.12,.9,.5,.06,'#ffe08a');mat_(b,1,0,'#ffb08a')}},
 {n:'Bé Hoa Mai',f(b){b.body('#ffe7b8');RG(b,5,(i,a)=>{b.s(Math.sin(a)*1.0,Math.cos(a)*1.0,-.35,.58,.58,.2,'#ffcf2e');b.s(Math.sin(a)*1.12,Math.cos(a)*1.12,-.22,.3,.3,.12,'#ffe27a')});RG(b,6,(i,a)=>{b.y(Math.sin(a)*.14,1.02,Math.cos(a)*.14+.1,.02,.02,.26,'#e8912e');b.s(Math.sin(a)*.18,1.18,Math.cos(a)*.18+.1,.05,.05,.05,'#e8512e')});mat_(b,1,0)}},
 {n:'Bé Bánh Tét',sh:'trung',f(b){b.body('#fff6d8');b.s(0,0,-.2,1.07,1.05,.96,'#4f9a48');for(const y of[-.55,.55])b.t(0,y,-.12,.9,.045,'#f3e3a8',1.57);b.t(0,0,.52,.84,.07,'#8fcf6a');b.s(0,1.12,-.1,.12,.2,.12,'#f3e3a8');b.s2(.18,1.22,-.1,.16,.06,.06,'#f3e3a8',.5);mat_(b,2,2)}},
 {n:'Bé Lân',sh:'bau',f(b){b.body('#ffb52e');RG(b,20,(i,a)=>b.s(Math.sin(a)*.98,Math.cos(a)*.9+.05,-.3,.3,.28,.24,i%2?'#e5344a':'#fff3d0'));b.k(0,1.35,.2,.15,.55,'#ffe48f',0,.2);b.s2(.42,.62,.72,.24,.1,.1,'#fff',.3);b.s(0,-.12,1.02,.17,.13,.1,'#e5344a');b.s2(.78,.95,.05,.2,.28,.1,'#e5344a',-.5);RG(b,3,(i)=>b.s((i-1)*.32,1.06,.35,.11,.11,.11,['#5fd08a','#ff7fb0','#62b8f5'][i]));mat_(b,0,3,'#ff7a4a',undefined,-.06)}}]});
/* ================= Thú mới cho hai máy ================= */
T.push(
{n:'Cún corgi',k:0,f(b){b.body('#eda04f');b.k2(.56,1.0,0,.34,.66,'#eda04f',-.32,0,.55);b.k2(.56,.98,.1,.2,.42,'#ffd9c8',-.32,0,.4);b.d(0,-.38,.62,.52,'#fff8ee');b.d(0,.4,.14,.42,'#fff8ee');b.muz('#fff8ee',D,-.24,.3,.22);b.eyes(.08);b.d(.02,-.56,.09,.1,'#ff7d92',0,2)}},
{n:'Sóc nâu',k:0,f(b){b.body('#c97b45');b.k2(.55,.98,0,.2,.42,'#c97b45',-.3);b.s(.95,.5,-.62,.42,.75,.4,'#a85f32',-.3);b.s(.72,1.15,-.6,.34,.34,.32,'#a85f32');b.d2(.42,-.35,.36,.34,'#ffe9cf');b.s(0,-.14,1.02,.09,.06,.06,D);b.smile(-.24);b.eyes(.08);b.s(0,-.62,.84,.16,.2,.14,'#e8b25c');b.s(0,-.48,.86,.18,.08,.16,'#7a4a28')}},
{n:'Vịt nón đỏ',k:0,f(b){b.body('#fffdf2');b.s(0,-.18,1.02,.34,.12,.26,'#ffb02e');b.s(0,-.26,.98,.28,.08,.2,'#f08f1e');b.s2(1,-.1,0,.14,.42,.3,'#fff3d0',.3);b.s(0,.78,-.05,.72,.4,.7,'#e8384f');b.s(0,.72,.62,.5,.08,.34,'#c4263c');b.eyes(.12)}},
{n:'Hamster má phính',k:1,f(b){b.body('#f7c98a');b.s2(.62,.78,0,.24,.24,.14,'#f7c98a');b.s2(.62,.79,.1,.15,.15,.08,'#ffb5b5');b.s2(.58,-.32,.55,.44,.38,.36,'#fff6e8');b.d(0,.62,.13,.34,'#e0a45e');b.s(0,-.14,1.02,.08,.055,.05,'#e0607a');b.smile(-.26);b.eyes(.1,'#ff9db0')}},
{n:'Cú mèo',k:1,f(b){b.body('#8d6bb8');b.k2(.62,1.0,.1,.18,.44,'#8d6bb8',-.5);b.d2(.36,.12,.38,.38,'#fff3dc');b.d2(.36,.12,.27,.27,'#ffd54a',0,1.6);b.d2(.36,.12,.17,.18,D,0,2.3);b.d2(.31,.18,.06,.06,'#fff',0,3);b.k(0,-.1,1.08,.12,.26,'#ff9a2e',2.9,.3);b.s2(1,-.12,0,.14,.5,.36,'#73529e',.25);for(const[x,y]of[[-.25,-.55],[0,-.62],[.25,-.55],[-.12,-.76],[.12,-.76]])b.d(x,y,.09,.06,'#c9b0e6')}},
{n:'Tắc kè hoa',k:2,f(b){b.body('#54c98d');b.k(0,1.02,-.25,.3,.7,'#ff8fb0',0,-.5,.3);['#ffd54a','#ff8a5a','#4fb8ec'].forEach((c,i)=>b.d2(.72-i*.1,.62-i*.42,.13,.1,c));b.s2(.62,.32,.62,.34,.34,.3,'#7fe0ac');b.s2(.68,.34,.82,.15,.15,.12,'#fff');b.s2(.7,.34,.92,.08,.09,.05,D);b.line([[-.5,-.3],[-.22,-.42],[.05,-.44],[.3,-.4],[.5,-.26]],.022,D);b.t(.95,-.5,-.35,.26,.09,'#54c98d',0,0);b.d2(.62,-.14,.12,.08,'#ff9d8c')}});
VIP.push(
{n:'Hồ ly chín đuôi',k:4,w:.6,f(b){b.body('#fff4ec');for(let i=0;i<9;i++){const a=(i-4)*.3;b.s(Math.sin(a)*1.05,Math.cos(a)*1.0+.05,-.75,.2,.55,.2,i%2?'#ffb3a0':'#fff4ec',-a);b.s(Math.sin(a)*1.4,Math.cos(a)*1.35+.05,-.75,.15,.2,.15,'#ff7a5c',-a)}b.k2(.58,.98,0,.3,.6,'#fff4ec',-.38,0,.6);b.k2(.58,.97,.1,.17,.38,'#ff9a86',-.38,0,.5);b.sh(0,.52,.12,HEART,'#ff5f6a',2);b.s(0,-.16,1.03,.08,.06,.06,D);b.smile(-.26);b.eyes(.06,'#ff9d8c')}},
{n:'Nai tuyết',k:4,w:.8,f(b){b.body('#bfe3ff');for(const s of[-1,1]){b.y(s*.42,1.2,0,.05,.07,.7,'#ffd54a',-s*.3);b.y(s*.68,1.38,0,.04,.05,.42,'#ffd54a',-s*1.0);b.y(s*.4,1.5,0,.035,.045,.36,'#ffd54a',s*.45);b.s(s*.86,1.5,0,.07,.07,.07,'#fff')}b.s2(.98,.48,0,.3,.14,.12,'#bfe3ff',.3);for(const[x,y]of[[-.3,.68],[.28,.72],[0,.52]])b.d(x,y,.08,.08,'#fff');b.muz('#fff','#f2476a');b.eyes(.06,'#ff9db0')}},
{n:'Gấu trúc ngọc',k:4,w:1,f(b){b.body('#eafff3');b.s2(.66,.74,0,.31,.31,.2,'#1f8f6a');b.d2(.38,.06,.22,.28,'#1f8f6a',-.5);b.d2(.35,.08,.095,.115,'#fff',0,2);b.d2(.34,.07,.065,.085,D,0,3);b.s(0,-.18,1.01,.1,.065,.05,'#1f8f6a');b.smile(-.28);b.t(0,-.72,0,.74,.09,'#ffd54a',1.57);b.s(0,-.84,.76,.16,.16,.08,'#3fd0a0');b.s2(.18,1.08,0,.26,.08,.12,'#6fcf7a',.5)}},
{n:'Cá voi sao',k:4,w:.5,f(b){b.body('#4668d8');b.d(0,-.62,.9,.6,'#dfe9ff');for(let i=0;i<4;i++)b.line([[-.5+i*.02,-.5-i*.1],[0,-.56-i*.1],[.5-i*.02,-.5-i*.1]],.012,'#a9bdf0');b.s2(1.05,-.25,0,.36,.12,.22,'#4668d8',-.4);b.s2(.32,.15,-1.2,.34,.1,.24,'#4668d8',.4);for(const[x,y]of[[-.55,.62],[.5,.7],[0,.85],[-.8,.3],[.82,.25]])b.sh(x,y,.09,STAR,'#ffe27a',2);b.y(0,1.12,-.1,.05,.07,.3,'#a9e4ff');b.s2(.16,1.36,-.1,.17,.1,.12,'#a9e4ff',.5);b.smile(-.18,0,.14);b.eyes(.05,'#ff9db0',.5)}});
/* ================= Dòng nhân vật: cùng một gương mặt, nhiều bộ đồ =================
   Mimo: tóc caramel, lọn xoăn tròn trên trán, mũi trái tim. Bủm: quái con xanh bạc hà, hai râu tròn, đốm sao trên trán. */
const mimo=(b,e,m,hair='#c98350')=>{b.body('#fff0e2');b.s(0,.36,-.26,1.05,.8,.92,hair);b.s2(.42,.62,.56,.36,.2,.22,hair,-.42);b.t(0,.9,.56,.13,.055,'#e2a06a');b.sh(0,-.13,.07,HEART,'#ff6f8f',2);mat_(b,e,m,'#ff9db0',[[-.37,.02,1.1],[.37,.02,1.1]],-.02);b.d2(.62,-.17,.035,.025,'#fff',0,3)};
const bum=(b,e,m,c='#9fe8cf',bare)=>{b.body(c);if(!bare)for(const s of[-1,1]){b.y(s*.42,1.02,.05,.06,.07,.4,c,-s*.35);b.s(s*.52,1.27,.05,.16,.16,.16,'#ffd54a')}b.d(0,-.62,.55,.36,'#ffffffcc'.slice(0,7),0,1);b.sh(0,.48,.1,STAR,'#ffd54a',2);mat_(b,e,m,'#ffa06a',[[-.45,.04,1.2],[.45,.04,1.2]],.04);b.s2(1.02,-.2,.15,.16,.22,.14,c,.5)};
BOX.push(
{n:'Rạp Xiếc',d:'Lại đây, lại đây, suất diễn sắp bắt đầu',c:'#e0503c',c2:'#fff1c9',lk:1.6,need:[3,3,1,0,0],v:5,f:[
 {n:'Bé Chú Hề',f(b){b.body('#fff3e8');for(const s of[-1,1])for(const[y,r]of[[.45,.38],[.1,.34],[.75,.3]])b.s(s*(1.0-y*.15),y,-.15,r,r,r,s>0?'#ff9a2e':'#ff7f3a');b.k(.1,1.25,0,.36,.7,'#4fb8ec',-.2);b.s(.18,1.62,0,.12,.12,.12,'#ffd54a');b.s(0,-.1,1.03,.17,.17,.15,'#f2384f');mat_(b,0,0,'#ff8fa0',undefined,-.08)}},
 {n:'Bé Ảo Thuật',sh:'trung',f(b){b.body('#ffdcc4');b.s(0,.42,-.28,1.02,.7,.9,'#4a3570');b.y(0,.98,0,.92,.92,.08,'#33264f');b.y(0,1.35,0,.52,.6,.75,'#33264f');b.y(0,1.1,0,.61,.61,.14,'#f2476a');b.s2(.15,1.85,0,.07,.24,.06,'#fff',-.15);b.s(0,1.72,0,.17,.14,.15,'#fff');mat_(b,2,0)}},
 {n:'Bé Lều Xiếc',sh:'tam',f(b){b.body('#fff3e0');RG(b,8,(i,a)=>b.s(Math.sin(a)*.42,.72,Math.cos(a)*.42,.3,.5,.3,i%2?'#f2476a':'#fff'));b.k(0,1.25,0,.42,.6,'#f2476a');b.y(0,1.65,0,.02,.02,.4,'#c98500');b.k(.13,1.76,0,.1,.24,'#ffd54a',-1.57,0,.3);RG(b,12,(i,a)=>b.s(Math.sin(a)*.86,.3,Math.cos(a)*.86,.17,.12,.1,i%2?'#ffd54a':'#4fb8ec'));mat_(b,1,1)}},
 {n:'Bé Sư Tử Xiếc',f(b){b.body('#ffc25c');RG(b,15,(i,a)=>b.s(Math.sin(a)*1.05,Math.cos(a)*1.0,-.28,.33,.33,.25,i%2?'#e0702c':'#f08a3c'));b.y(0,1.12,.1,.3,.42,.3,'#f2476a');b.s(0,1.32,.1,.12,.12,.12,'#ffd54a');b.muz('#fff1d8','#a8432f',-.28,.3,.2);mat_(b,0,3,'#ff8f6a',undefined,-.2)}}]},
{n:'Ban Nhạc Nhí',d:'Một hai ba bốn, lên nhạc',c:'#5b57d6',c2:'#ffe3f0',lk:1.7,need:[2,4,1,0,0],v:5,f:[
 {n:'Bé Trống Cơm',sh:'hop',f(b){b.body('#ffdca8');b.y(0,.92,0,.98,.98,.16,'#e8485c');b.y(0,1.02,0,.88,.88,.06,'#fffaf0');b.y(0,-.88,0,.98,.98,.16,'#e8485c');for(const s of[-1,1]){b.y(s*.35,1.35,.1,.045,.045,.9,'#c98a55',s*.8);b.s(s*.04,1.12,.1,.1,.1,.1,'#c98a55')}mat_(b,0,0)}},
 {n:'Bé Micro',f(b){b.body('#ffe2ea');b.s(0,.42,-.12,1.08,.86,1.0,'#8f97ab');b.t(0,.2,-.05,1.04,.09,'#ffd54a',1.45);for(let i=0;i<22;i++){const a=i*2.4,y=.6+(i/22)*.62,q=Math.sqrt(Math.max(.04,1-((y-.42)/.86)**2));b.s(Math.sin(a)*q*1.05,y,Math.cos(a)*q-.12,.06,.06,.06,'#c5cbd8')}mat_(b,1,1,'#ff8fb0',undefined,.0)}},
 {n:'Bé Đàn Guitar',sh:'trung',f(b){b.body('#f0b56a');b.t(0,-.02,.42,.82,.05,'#a8652e');b.q(0,1.35,0,.26,.9,.14,'#7a4524');b.q(0,1.88,0,.4,.3,.14,'#5c3319');for(const s of[-1,1])for(let i=0;i<2;i++)b.s(s*.25,1.8+i*.15,0,.06,.05,.06,'#ffd54a');for(let i=-1;i<2;i++)b.q(i*.07,1.35,.08,.015,.9,.01,'#fff');mat_(b,2,2)}},
 {n:'Bé DJ',sh:'bau',f(b){b.body('#d9c9ff');b.s(0,.42,-.24,1.04,.74,.94,'#ff5fa8');b.t(0,.2,-.05,1.1,.1,'#33264f');b.s2(1.08,-.02,.05,.2,.32,.32,'#33264f');b.s2(1.2,-.02,.05,.12,.22,.22,'#66e0ff');b.line([[-.62,.24],[0,.3],[.62,.24]],.12,'#33264f');b.s2(.36,.34,.96,.26,.09,.05,'#66ffcf');mat_(b,1,3,'#ff7fc0',undefined,-.02)}}]},
{n:'Mimo Đi Làm',ln:'Mimo',d:'Mimo thử hết nghề này tới nghề khác',c:'#4fa9e0',c2:'#fff0e2',lk:1.2,need:[4,1,0,0,0],v:3,f:[
 {n:'Mimo Bác Sĩ',f(b){mimo(b,0,0);b.y(0,1.02,.05,.62,.6,.4,'#fff');b.q(0,1.05,.68,.1,.26,.04,'#f2476a');b.q(0,1.05,.68,.26,.1,.04,'#f2476a');b.t(0,-.72,.1,.72,.05,'#5a6478',1.4);b.s(0,-.86,.78,.13,.13,.07,'#cfd6e2')}},
 {n:'Mimo Đầu Bếp',f(b){mimo(b,1,0);b.y(0,1.0,0,.66,.66,.3,'#fff');RG(b,7,(i,a)=>b.s(Math.sin(a)*.42,1.36,Math.cos(a)*.42,.36,.3,.36,'#fff'));b.s(0,1.5,0,.4,.3,.4,'#fff');b.s2(.2,-.84,.72,.2,.12,.08,'#f2476a',.4)}},
 {n:'Mimo Cứu Hoả',f(b){mimo(b,2,1);b.s(0,.72,-.1,1.02,.6,1.0,'#e8384f');b.y(0,.72,.0,1.2,1.22,.08,'#c4263c');b.s(0,1.0,.78,.2,.24,.08,'#ffd54a',0,-.4);b.s(0,1.3,-.1,.16,.14,.7,'#ffd54a')}},
 {n:'Mimo Phi Công',f(b){mimo(b,1,0);b.s(0,.4,-.2,1.12,.92,1.0,'#8a5a38');b.s2(1.02,-.3,.05,.18,.4,.26,'#8a5a38');for(const s of[-1,1]){b.t(s*.36,.68,.78,.24,.07,'#ffd54a');b.s(s*.36,.68,.78,.22,.22,.08,'#a9e4ff')}b.t(0,-.76,.0,.76,.12,'#fff',1.57)}}]},
{n:'Mimo Bốn Mùa',ln:'Mimo',d:'Một năm bốn bộ đồ, bộ nào cũng xinh',c:'#6fbf73',c2:'#fff0e2',lk:1.4,need:[4,2,0,0,0],v:5,f:[
 {n:'Mimo Mùa Xuân',f(b){mimo(b,1,0);b.t(0,.78,-.05,.72,.1,'#6fbf5a',1.4);RG(b,8,(i,a)=>{const x=Math.sin(a)*.72,z=Math.cos(a)*.7-.05,y=.84+z*-.12;b.s(x,y,z,.17,.13,.17,['#ff8fb5','#ffd54a','#c79bff','#fff'][i%4]);b.s(x,y+.1,z,.06,.05,.06,'#ff9a2e')})}},
 {n:'Mimo Mùa Hạ',f(b){mimo(b,2,0);b.y(0,.78,0,1.42,1.46,.07,'#f2d28a');b.s(0,.86,0,.76,.56,.76,'#f7dda0');b.t(0,.86,0,.76,.08,'#4fb8ec',1.57);b.s(.62,.98,.42,.18,.18,.1,'#ff7f50')}},
 {n:'Mimo Mùa Thu',f(b){mimo(b,3,0,'#a85f38');b.s(0,.78,-.05,.96,.44,.9,'#c8643c',.12);b.s(.05,1.2,-.05,.1,.12,.1,'#c8643c');for(const[x,y,r]of[[-.7,.92,.5],[.62,1.02,-.4],[0,-.86,.1]])b.s(x,y,.42,.22,.13,.05,'#f0922e',r);b.t(0,-.76,0,.76,.14,'#e8b04a',1.57)}},
 {n:'Mimo Mùa Đông',f(b){mimo(b,1,1);b.s(0,.46,-.18,1.1,.84,1.0,'#7fc8f0');RG(b,15,(i,a)=>b.s(Math.sin(a)*1.0,.42+Math.cos(a)*.12,Math.cos(a)*.92,.18,.17,.18,'#fff'));b.s(0,1.38,-.1,.26,.26,.26,'#fff');b.t(0,-.78,0,.78,.16,'#f2476a',1.57);b.s(.4,-.98,.62,.13,.26,.09,'#f2476a',.2)}}]},
{n:'Mimo Ngủ Ngoan',ln:'Mimo',d:'Suỵt, Mimo đang mơ',c:'#8f8be0',c2:'#fff0e2',lk:1.8,need:[3,3,2,0,0],v:6,f:[
 {n:'Mimo Mũ Ngủ',f(b){mimo(b,3,0);b.s(0,.6,-.12,1.04,.62,.96,'#a9c4ff');b.k(.35,1.3,-.1,.5,.95,'#a9c4ff',-.75);b.s(.82,1.42,-.1,.18,.18,.18,'#fff');b.t(0,.42,-.06,1.0,.1,'#fff',1.42)}},
 {n:'Mimo Gối Mây',f(b){mimo(b,3,1);for(const[x,y,r]of[[0,.95,.5],[-.6,.78,.42],[.6,.78,.42],[-1.0,.35,.34],[1.0,.35,.34],[-.95,-.55,.3],[.95,-.55,.3]])b.s(x,y,-.35,r,r*.9,r,'#fff')}},
 {n:'Mimo Trăng Khuyết',f(b){mimo(b,1,0);b.s(0,.42,-.25,1.08,.82,.95,'#4a5bb5');for(let i=0;i<13;i++){const a=-.9+i*.2,w=Math.sin(i/12*Math.PI);b.s(.1+Math.cos(a+1.4)*.52,1.35+Math.sin(a+1.4)*.52,0,.07+w*.13,.07+w*.13,.1,'#ffe27a')}for(const[x,y]of[[-.7,.75],[.75,.62]])b.s(x,y,.42,.06,.06,.06,'#ffe27a')}},
 {n:'Mimo Sao Băng',f(b){mimo(b,1,1,'#7fa6ff');RG(b,5,(i,a)=>b.k(Math.sin(a)*.24,1.32+Math.cos(a)*.24,.1,.16,.38,'#ffd23b',-a,0,.7));b.s(0,1.32,.1,.22,.22,.14,'#ffe27a');['#ff8fb5','#ffd54a','#8fe0c0'].forEach((c,i)=>b.s(-.35-i*.1,1.28-i*.16,-.4-i*.16,.12,.1,.6,c,0,.5))}}]},
{n:'Bủm Phá Phách',ln:'Bủm',d:'Bủm mặc đồ này là y như rằng có chuyện',c:'#35b592',c2:'#e4fff4',lk:1.3,need:[4,2,0,0,0],v:4,f:[
 {n:'Bủm Cướp Biển',sh:'bau',f(b){bum(b,0,3,undefined,1);b.s(0,.72,-.05,1.02,.5,.96,'#e8384f');b.s2(.62,.98,.1,.6,.26,.2,'#33264f',.35);b.s(0,1.12,.1,.4,.3,.2,'#33264f');b.s(0,1.08,.3,.13,.13,.05,'#fff');b.s(1.05,.45,-.1,.12,.3,.1,'#e8384f',.5)}},
 {n:'Bủm Ninja',sh:'bau',f(b){bum(b,2,2,undefined,1);b.s(0,.52,-.12,1.06,.68,1.0,'#3a3f63');b.t(0,.4,0,1.0,.11,'#f2476a',1.42);b.s(1.0,.35,-.45,.36,.1,.07,'#f2476a',-.4);b.s(1.05,.16,-.45,.34,.09,.07,'#f2476a',.2);b.s(0,-.72,.02,.95,.38,.92,'#3a3f63')}},
 {n:'Bủm Siêu Nhân',sh:'bau',f(b){bum(b,1,3);b.s(0,-.2,-.72,1.1,1.05,.22,'#f2384f');b.t(0,-.66,0,.86,.09,'#f2384f',1.57);b.s(0,-.72,.76,.2,.16,.08,'#ffd54a');for(const s of[-1,1])b.line([[s*.2,.27],[s*.45,.33],[s*.74,.2]],.05,'#4f7be0')}},
 {n:'Bủm Đội Vương Miện',sh:'bau',f(b){bum(b,1,0,'#ffd98a',1);b.y(0,.96,0,.6,.56,.24,'#ffb81e');RG(b,7,(i,a)=>{b.k(Math.sin(a)*.56,1.24,Math.cos(a)*.56,.13,.38,'#ffb81e');b.s(Math.sin(a)*.56,1.46,Math.cos(a)*.56,.07,.07,.07,['#f2476a','#4fb8ec','#7ad88f'][i%3])});RG(b,14,(i,a)=>b.s(Math.sin(a)*.9,-.7,Math.cos(a)*.86,.2,.17,.2,'#fff'))}}]},
{n:'Bủm Ăn Vặt',ln:'Bủm',d:'Bụng Bủm là cái túi không đáy',c:'#f09a3a',c2:'#e4fff4',lk:1.5,need:[3,3,0,0,0],v:5,f:[
 {n:'Bủm Kem Ốc Quế',sh:'bau',f(b){bum(b,0,3,undefined,1);b.s(0,.78,0,.78,.46,.78,'#ff9ec2');b.s(.4,.7,.52,.14,.26,.1,'#ff9ec2',0,-.3);b.k(.1,1.55,0,.52,1.0,'#e0a35c',-.15);b.t(.03,1.14,0,.5,.07,'#c98540',1.45)}},
 {n:'Bủm Bắp Rang',sh:'bau',f(b){bum(b,1,0,undefined,1);RG(b,12,(i,a)=>b.q(Math.sin(a)*.62,.98,Math.cos(a)*.6,.26,.5,.26,i%2?'#f2384f':'#fff'));for(let i=0;i<16;i++){const a=i*2.4,q=.12+(i%4)*.14;b.s(Math.sin(a)*q,1.3+(i%3)*.1,Math.cos(a)*q,.17,.15,.17,i%3?'#fff3c4':'#ffe08a')}}},
 {n:'Bủm Khoai Chiên',sh:'bau',f(b){bum(b,2,3,undefined,1);b.y(0,.98,0,.66,.54,.46,'#e8384f');for(let i=0;i<11;i++){const a=i*2.4,q=.1+(i%3)*.17;b.q(Math.sin(a)*q,1.4+(i%4)*.08,Math.cos(a)*q,.13,.75,.13,i%2?'#ffd54a':'#ffc52e')}b.sh(0,.62,.12,STAR,'#ffd54a',3)}},
 {n:'Bủm Lẩu Sôi',sh:'bau',f(b){bum(b,0,1,'#ffb59a',1);b.y(0,.95,0,.92,.72,.38,'#5a6478');b.t(0,1.12,0,.9,.07,'#cfd6e2',1.57);b.y(0,1.1,0,.86,.86,.06,'#e8583a');b.s2(1.05,.98,0,.2,.08,.12,'#33264f');for(const[x,z,c]of[[-.4,.3,'#fff3d6'],[.35,.35,'#f08a8a'],[0,-.3,'#7fcf6a'],[.5,-.2,'#fff3d6'],[-.45,-.25,'#ffb52e'],[.05,.15,'#7fcf6a']])b.s(x,1.2,z,.19,.12,.17,c);for(const s of[-1,0,1])b.s(s*.4,1.62+(s?0:.18),0,.12,.18,.1,'#fff')}}]},
{n:'Bủm Vườn Bí Mật',ln:'Bủm',d:'Mỗi bé trồng một thứ kỳ lạ trên đầu',c:'#b06bd8',c2:'#e4fff4',lk:2,need:[3,4,2,0,0],v:7,f:[
 {n:'Bủm Xương Rồng',sh:'trung',f(b){bum(b,0,0,'#7fcf8a',1);for(let i=0;i<34;i++){const y=1-(i+.5)/34*1.8,q=Math.sqrt(1-y*y),a=i*2.4,x=Math.cos(a)*q,z=Math.sin(a)*q;if(z>.45&&y<.62&&y>-.7)continue;b.s(x,y,z,.05,.05,.05,'#fff')}RG(b,6,(i,a)=>b.s(Math.sin(a)*.2,1.1,Math.cos(a)*.2,.17,.12,.17,'#ff7fb0'));b.s(0,1.16,0,.12,.1,.12,'#ffd54a');b.s2(1.0,.3,0,.2,.34,.2,'#7fcf8a',-.3)}},
 {n:'Bủm Nấm Đêm',sh:'bau',f(b){bum(b,3,1,undefined,1);b.s(0,.86,0,1.24,.52,1.2,'#7a6cf0');for(const[x,y,z,r]of[[0,1.34,.2,.17],[-.6,1.12,.55,.15],[.62,1.14,.5,.13],[-1.0,.95,.0,.12],[1.02,.95,.1,.12],[.05,1.02,1.05,.12]])b.s(x,y,z,r,r*.5,r,'#8dfff0')}},
 {n:'Bủm Đèn Lồng',sh:'bau',f(b){bum(b,1,0,'#ffcf9a',1);RG(b,10,(i,a)=>b.s(Math.sin(a)*.46,1.12,Math.cos(a)*.46,.2,.42,.2,i%2?'#f2384f':'#ff6a4a'));b.y(0,1.55,0,.34,.42,.14,'#ffc52e');b.y(0,.72,0,.46,.36,.12,'#ffc52e');b.y(0,1.72,0,.03,.03,.25,'#7a4a24')}},
 {n:'Bủm Hoa Pha Lê',sh:'bau',f(b){bum(b,1,1,'#c9b6ff',1);RG(b,7,(i,a)=>b.k(Math.sin(a)*.34,1.16,Math.cos(a)*.34,.2,.85,['#8fe6ff','#ffb0e0','#e6fbff'][i%3],-Math.sin(a)*.5,Math.cos(a)*.5));b.k(0,1.4,0,.22,1.05,'#ffffff');RG(b,9,(i,a)=>b.s(Math.sin(a)*.72,.72,Math.cos(a)*.7,.18,.08,.18,'#7ad8a8'))}}]});
const CAT=[['Đồ ăn',['Tiệm Kẹo','Bánh Ngọt','Bữa Sáng','Vườn Rau Củ','Trái Cây Mọng','Quán Việt Nam']],['Thiên nhiên',['Vườn Côn Trùng','Đại Dương','Thời Tiết','Quái Vật Nhí','Vũ Trụ','Khủng Long Con']],['Lễ hội',['Giáng Sinh','Thể Thao','Rạp Xiếc','Ban Nhạc Nhí','Xứ Cổ Tích','Tết Rộn Ràng']],['Mimo, Bủm',['Mimo Đi Làm','Mimo Bốn Mùa','Mimo Ngủ Ngoan','Bủm Phá Phách','Bủm Ăn Vặt','Bủm Vườn Bí Mật']]];
{const o=CAT.flatMap(c=>c[1]);BOX.sort((a,b)=>o.indexOf(a.n)-o.indexOf(b.n))}
const FIG=BOX.flatMap((s,i)=>s.f.map((t,j)=>Object.assign(t,{k:j===3?7:6,box:i})));
const DEX=[...T,...VIP.filter(t=>t.k===4),...FIG],BY=Object.fromEntries([...DEX,...VIP].map(t=>[t.n,t]));
const KIND=['Thường','Hiếm','Siêu hiếm','Secret','VIP','Quà','Blind box','Blind box secret'],PAY=[2,4,10,30,8],SELL=[1,3,8,0,12],SECRET=.02;

/* ================= Lưu tiến trình: ghi cùng lúc vào mọi chỗ trình duyệt cho phép ================= */
const KEY='gapthu1',DEF=()=>({xu:15,got:{},bag:{},lv:0,snd:true,ve:0,vx:0,vg:0,fs:[0,0,0],eyes:{},eb:{},room:[],at:0,lp:0,gm:0,ac:0,dm:0,bs:0,vk:0,ub:{},bp:[]});
const stores=()=>{const l=[];for(const f of[()=>localStorage,()=>parent!==self&&parent.localStorage,()=>top!==self&&top!==parent&&top.localStorage])try{const s=f();if(s&&!l.includes(s))l.push(s)}catch(e){}return l};
const idb=(m,f)=>new Promise(r=>{try{const q=indexedDB.open('gapthu',1);q.onupgradeneeded=()=>q.result.createObjectStore('s');q.onerror=()=>r();q.onsuccess=()=>{try{const t=q.result.transaction('s',m),x=f(t.objectStore('s'));t.oncomplete=()=>r(x.result);t.onerror=()=>r()}catch(e){r()}}}catch(e){r()}});
let S=DEF(),canSave=false,idbT=0;
const num=(x,a=1e7)=>Math.max(0,Math.min(a,Math.floor(+x)||0)),cnts=(o,ok)=>Object.fromEntries(Object.entries(o&&typeof o==='object'?o:{}).filter(([n,v])=>ok(n)&&num(v)).map(([n,v])=>[n,num(v,99999)]));
function clean(o){ // chỉ nhận dữ liệu hợp lệ, kể cả khi dán mã từ nơi khác
  const d=DEF(),s={...d};if(!o||typeof o!=='object')o={};for(const k of['xu','ve','vx','vg','at','hc','lp','gm','ac','dm','bs','vk'])s[k]=num(o[k]??d[k],k==='at'?1e15:1e9);s.lv=num(o.lv,2);s.lp%=8;s.gm%=5;s.bs%=63;s.snd=o.snd!==false;if(typeof o.hd==='string')s.hd=o.hd.slice(0,12);
  const fig=n=>BY[n]?.k>5,toy=n=>BY[n]&&BY[n].k<5;s.got=cnts(o.got,n=>!!BY[n]);s.bag=cnts(o.bag||o.got,toy);s.fs=[0,1,2].map(i=>num(o.fs?.[i],999));
  const ey=q=>Object.fromEntries(Object.entries(q||{}).filter(([n,v])=>fig(n)&&Array.isArray(v)).map(([n,v])=>[n,Z12().map((_,i)=>num(v[i],9999))]));
  s.eyes=o.eyes?ey(o.eyes):Object.fromEntries(FIG.filter(t=>s.got[t.n]).map(t=>[t.n,[s.got[t.n],...Array(11).fill(0)]]));s.eb=ey(o.eb||s.eyes);
  s.room=Array.isArray(o.room)?o.room.filter(x=>Array.isArray(x)&&fig(x[0])).map(x=>[x[0],num(x[1],11)]).slice(0,10):Object.keys(s.eb).slice(0,10).map(n=>[n,s.eb[n].findIndex(x=>x)]).filter(x=>x[1]>=0);
  s.ub=cnts(o.ub,ok8);s.bp=Array.isArray(o.bp)?o.bp.filter(ok8).slice(0,N8):[];s.home=cleanHome(o.home);return s}
function save(){S.at=Date.now();const j=JSON.stringify(S);canSave=false;for(const s of stores())try{s.setItem(KEY,j);canSave=true}catch(e){}clearTimeout(idbT);idbT=setTimeout(()=>idb('readwrite',s=>s.put(j,KEY)),400)}
async function load(){const l=[];for(const s of stores())try{const j=s.getItem(KEY);if(j)l.push(JSON.parse(j))}catch(e){}try{const j=await Promise.race([idb('readonly',s=>s.get(KEY)),new Promise(r=>setTimeout(r,1500))]);if(j)l.push(JSON.parse(j))}catch(e){}
  l.sort((a,b)=>(+b.at||0)-(+a.at||0));S=clean(l[0]);try{navigator.storage?.persist?.().catch(()=>{})}catch(e){}}
const enc=()=>{const b=new TextEncoder().encode(JSON.stringify(S));let s='';for(const c of b)s+=String.fromCharCode(c);return'GTB1.'+btoa(s)},dec=t=>{const s=atob(t.replace(/\s/g,'').replace(/^GTB1\./,''));return JSON.parse(new TextDecoder().decode(Uint8Array.from(s,c=>c.charCodeAt(0))))};
const inApp=/FBAN|FBAV|Zalo|Instagram|Line\/|TikTok|musical_ly|Messenger/i.test(navigator.userAgent);
const eyesOf=t=>S.eyes[t.n]||[],best=t=>{const e=eyesOf(t);for(let i=11;i>=0;i--)if(e[EO[i]])return EO[i];return 0},say=t=>{$('msg').textContent=t};
const COST=[1,10];let tab=0,mc=0,nud=1;
function ui(){
  $('xu').textContent=S.xu;const c=COST[mc],poor=S.xu<c;
  $('go').innerHTML=mc===0&&poor?'+5 xu':`Gắp<small>${c} xu</small>`;$('go').disabled=claw.st!=='idle'||(mc===1&&poor);if(tab===8){$('go').innerHTML='Gắp<small>10 xu</small>';$('go').disabled=b8S<2||!CR||CR.c.st!=='idle'||S.xu<10}
  const u=DEX.filter(t=>S.got[t.n]).length;$('cnt').textContent=u+'/'+DEX.length;$('bs').setAttribute('aria-label',`Bộ sưu tập, có ${u} trên ${DEX.length} món`);
  $('nud').disabled=!nud;$('snd').textContent='Âm thanh: '+(S.snd?'bật':'tắt');
}
function shelf(){
  const u=DEX.filter(t=>S.got[t.n]).length,eg=FIG.reduce((a,t)=>a+eyesOf(t).filter(x=>x).length,0);
  const cell=t=>{const fig=t.k>5,n=S.got[t.n]|0,h=(t.k===3||t.k===7)&&!n,g=fig?(S.eb[t.n]||[]).reduce((a,x)=>a+x,0):S.bag[t.n]|0,e=eyesOf(t);return `<li class="${n?'':'no'}${t.k===3||t.k===7?' s':''}"><img src="${fig&&n?thumb(t,best(t)):t.src}" alt="">${g?`<i>×${g}</i>`:''}${h?'???':t.n}<small>${fig?(n?EYE[best(t)].n:t.k===7?'Secret':'Chưa có'):KIND[t.k]}</small>${fig?`<span class="dots" aria-label="${e.filter(x=>x).length} trên 12 loại mắt">${EO.map(v=>`<u style="${e[v]?'background:'+EYE[v].c:''}"></u>`).join('')}</span>`:''}</li>`};
  $('sum').textContent=`Đã có ${u}/${DEX.length} món và ${eg}/${FIG.length*12} kiểu mắt. Mười hai chấm dưới mỗi bé blind box là mười hai loại mắt, từ thường tới cầu vồng.`;
  $('shelf').innerHTML=[['Thú máy thường',T],['Thú máy VIP',VIP.filter(t=>t.k===4)],...BOX.map(b=>['Blind box '+b.n,b.f])].map(([h,l])=>`<h3>${h} (${l.filter(t=>S.got[t.n]).length}/${l.length})</h3><ul class="gr">${l.map(cell).join('')}</ul>`).join('');
}
/* ================= Âm thanh ================= */
let ac;
function beep(f,d=.1,type='square',v=.05,to=f,at=0){if(!S.snd)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();
  const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+at;o.type=type;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(to,t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+d)}catch(e){}}
const tune=(a,s=.1)=>a.forEach((f,i)=>beep(f,.2,'triangle',.12,f,i*s));

/* ================= Vật lý ================= */
const R=2,CH=-.76,CZ=.76,CW=.06,WH=.95,HOME=[-1.4,1.4],LIM=1.5,RAIL=4.42,TOP=3.5,GR=.0016,DISC=[.4,-.4,1.55];
const boxes=[[CH,CH+CW,CZ-CW,R],[-R,CH+CW,CZ-CW,CZ]];
/* G: lực khép càng, w: còn lại bao nhiêu lực khi lên tới đỉnh, f: độ bám, d: độ tắt dần của cú đung đưa */
const LV=[{G:.0009,w:.8,f:.05,d:1.8},{G:.00053,w:.65,f:.035,d:1.4},{G:.00032,w:.6,f:.03,d:1.1}],LX={G:.00038,w:.55,f:.03,d:1.1};
const claw={x:HOME[0],z:HOME[1],y:TOP,vx:0,vz:0,ax:0,az:0,wx:0,wz:0,st:'idle',t:0,th:[.42,.42,.42],tp:[.42,.42,.42],res:0,rc:0,luck:1,had:0,won:0};
const pit=[0,0];let lucky=false,toys=[],spawn=[],spin=.45,disca=0;const store=[null,null];
const cfg=()=>mc?LX:LV[S.lv];
function pick(){
  if(mc){let r=Math.random()*VIP.reduce((a,t)=>a+t.w,0);return VIP.find(t=>(r-=t.w)<0)||VIP[0]}
  const sec=toys.filter(t=>t.t.k===3).length;let r=Math.random(),k;if(r<SECRET&&sec<2)k=3;else{r=Math.random();k=r<.09?2:r<.38?1:0}const l=T.filter(t=>t.k===k);return l[Math.random()*l.length|0]}
const qv=new THREE.Quaternion(),ev=new THREE.Euler(),ax=new V3();
function make(x,y,z){const t=pick(),m=new THREE.Mesh(t.geo,t.k>2?shiny:plush),r=mc?(t.k===5?.42:rnd(.46,.54)):t.k===3?.47:rnd(.42,.48);m.scale.setScalar(r);m.castShadow=m.receiveShadow=true;
  if(t.k===3||t.k===5)m.add(sparks());scene.add(m);
  const o={t,m,r,x,y,z,px:x,py:y,pz:z,s:0,sv:0,ly:0,w:Math.pow(.45/r,2),tq:new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd(-.6,-.2),rnd(-.55,.55),rnd(-.3,.3)))};
  m.quaternion.copy(o.tq);toys.push(o);return o}
const drop=t=>{scene.remove(t.m)};
/* các điểm va chạm trên 3 ngón càng và đầu càng */
const PT=[[.42,-.28,.06],[.52,-.54,.06],[.47,-.84,.06],[.34,-1.03,.07],[.18,-1.14,.085]],SPH=[];
for(let i=0;i<3;i++)for(const p of PT)SPH.push({i,p,r:p[2],x:0,y:0,z:0,ox:0,oy:0,oz:0,tx:0,ty:0,tz:0});
SPH.push({i:-1,p:[0,-.12],r:.2,x:0,y:0,z:0,ox:0,oy:0,oz:0,tx:0,ty:0,tz:0});
const len=()=>RAIL-claw.y,rq=new THREE.Quaternion(),vv=new V3();
const hx=()=>claw.x+Math.sin(claw.ax)*len(),hz=()=>claw.z+Math.sin(claw.az)*len();
function pose(){
  const c=claw,L=len();rq.setFromEuler(ev.set(-c.az,0,c.ax));
  for(const s of SPH){s.ox=s.x;s.oy=s.y;s.oz=s.z;
    if(s.i<0)vv.set(0,-L+s.p[1],0);
    else{const a=c.th[s.i],cs=Math.cos(a),sn=Math.sin(a),px=s.p[0]*cs-s.p[1]*sn,py=s.p[0]*sn+s.p[1]*cs,f=s.i*TAU/3+Math.PI/2,cf=Math.cos(f),sf=-Math.sin(f);
      vv.set(-py*cf,px,-py*sf).applyQuaternion(rq);s.tx=vv.x;s.ty=vv.y;s.tz=vv.z;vv.set((.12+px)*cf,-L-.1+py,(.12+px)*sf)}
    vv.applyQuaternion(rq);s.x=c.x+vv.x;s.y=RAIL+vv.y;s.z=c.z+vv.z}
}
function step(){
  const c=claw,gf=cfg().f*(lucky?1.6:1),wp=c.st==='close'||c.st==='lift'||c.st==='carry'||c.st==='wait'?.5:c.st==='drop'?.25:0;c.res=0;pose();
  const w=mc?spin/120:0;
  for(const t of toys){
    const vx=clamp((t.x-t.px)*.996,-.12,.12),vy=clamp((t.y-t.py)*.996,-.12,.12),vz=clamp((t.z-t.pz)*.996,-.12,.12),sp=Math.hypot(vx,vz);
    const hit=Math.abs(vy-t.ly);if(hit>.02)t.sv+=Math.min(.05,hit*.55);t.ly=vy-GR;t.sv+=-t.s*.05;t.sv*=.9;t.s+=t.sv;
    t.px=t.x;t.py=t.y;t.pz=t.z;t.x+=sp<.0002?0:vx;t.y+=vy-GR;t.z+=sp<.0002?0:vz;
    if(sp>.0008){ax.set(vz/sp,0,-vx/sp);t.m.quaternion.premultiply(qv.setFromAxisAngle(ax,sp/t.r*.75))}
    t.m.quaternion.slerp(t.tq,.005);t.nr=Math.hypot(t.x-SPH[15].x,t.y-SPH[15].y+.5,t.z-SPH[15].z)<1.5}
  for(let k=0;k<6;k++){
    for(let i=0;i<toys.length;i++)for(let j=i+1;j<toys.length;j++){
      const a=toys[i],b=toys[j],dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,m=a.r+b.r,q=dx*dx+dy*dy+dz*dz;if(q>=m*m)continue;
      const d=Math.sqrt(q)||.001,p=(m-d)/d*.4,u=a.w/(a.w+b.w),e=1-u;
      a.x-=dx*p*u;a.y-=dy*p*u;a.z-=dz*p*u;b.x+=dx*p*e;b.y+=dy*p*e;b.z+=dz*p*e;
      for(const t of[a,b]){t.px+=(t.x-t.px)*.025;t.py+=(t.y-t.py)*.025;t.pz+=(t.z-t.pz)*.025}}
    for(const t of toys){if(!t.nr)continue;
      for(const s of SPH){const dx=t.x-s.x,dy=t.y-s.y,dz=t.z-s.z,m=t.r+s.r,q=dx*dx+dy*dy+dz*dz;if(q>=m*m)continue;
        const d=Math.sqrt(q)||.001,nx=dx/d,ny=dy/d,nz=dz/d,nt=s.i<0?0:nx*s.tx+ny*s.ty+nz*s.tz,g=t.w+wp*nt*nt,l=Math.min(.05,(m-d)*.8)/g;
        t.x+=nx*l*t.w;t.y+=ny*l*t.w;t.z+=nz*l*t.w;
        if(wp&&nt){const da=-nt*l*wp;c.th[s.i]+=da;for(const o of SPH)if(o.i===s.i){o.x+=o.tx*da;o.y+=o.ty*da;o.z+=o.tz*da}}
        if(ny<0)c.res-=ny*l*(s.i<0?1:.08);
        const L=len();c.wx-=nx*l*14/L;c.wz-=nz*l*14/L; // thú đẩy ngược làm càng lắc
        t.px+=((t.x-t.px)-(s.x-s.ox))*gf;t.py+=((t.y-t.py)-(s.y-s.oy))*gf;t.pz+=((t.z-t.pz)-(s.z-s.oz))*gf}}
    for(const t of toys){const L=R-t.r;
      t.x=clamp(t.x,-L,L);t.z=clamp(t.z,-L,L);if(t.y>4.1)t.y=4.1;
      if(!(t.x<CH+CW/2&&t.z>CZ-CW/2)&&t.y<t.r&&t.y>-.2){t.y=t.r;let sx=0,sz=0;const ox=t.x-DISC[0],oz=t.z-DISC[1];if(w&&ox*ox+oz*oz<DISC[2]*DISC[2]){sx=oz*w;sz=-ox*w}t.px+=((t.x-t.px)-sx)*.07;t.pz+=((t.z-t.pz)-sz)*.07}
      for(const[x0,x1,z0,z1]of boxes){const dx=t.x-clamp(t.x,x0,x1),dy=t.y-Math.min(t.y,WH),dz=t.z-clamp(t.z,z0,z1),d=Math.hypot(dx,dy,dz);
        if(d<t.r&&d>.0001){const p=(t.r-d)/d;t.x+=dx*p;t.y+=dy*p;t.z+=dz*p}}}
  }
}
/* ================= Càng gắp ================= */
const joy={x:0,y:0},keys={};
const grabbed=()=>toys.filter(t=>t.y>2&&Math.hypot(t.x-hx(),t.y-claw.y+.8,t.z-hz())<.85);
function to(s){claw.st=s;claw.t=0;if(s==='idle'||s==='drop')ui()}
function moveClaw(dt){
  const c=claw,K=cfg();c.t+=dt;let wx=0,wz=0,acc=9;
  if(c.st==='idle'&&tab<2&&!open()){let jx=(keys.r|0)-(keys.l|0)||joy.x,jy=(keys.u|0)-(keys.d|0)||joy.y;const m=Math.hypot(jx,jy);if(m>1){jx/=m;jy/=m}
    const s=Math.sin(cam.az),k=Math.cos(cam.az);wx=(jx*k-jy*s)*2.3;wz=(-jx*s-jy*k)*2.3;acc=17}
  if(c.st==='carry'){const dx=HOME[0]-c.x,dz=HOME[1]-c.z,d=Math.hypot(dx,dz)||1,v=1.7*clamp(d/.35,.12,1);wx=dx/d*v;wz=dz/d*v}
  const ox=c.vx,oz=c.vz,A=acc*dt;c.vx+=clamp(wx-c.vx,-A,A);c.vz+=clamp(wz-c.vz,-A,A);c.x+=c.vx*dt;c.z+=c.vz*dt;
  for(const[p,v]of[['x','vx'],['z','vz']])if(Math.abs(c[p])>LIM){c[p]=Math.sign(c[p])*LIM;c[v]*=-.15}
  const sw=.5/Math.sqrt(len()),kk=34/Math.sqrt(len());
  for(const[a,o,v,p]of[['ax','wx','vx',ox],['az','wz','vz',oz]]){c[o]+=(-kk*c[a]-K.d*c[o]-(c[v]-p)/dt*sw)*dt;c[o]=clamp(c[o],-3,3);c[a]=clamp(c[a]+c[o]*dt,-.5,.5)}
  // ngón càng: có lực khép hữu hạn nên thú nặng hoặc lệch sẽ banh càng ra
  const shut=c.st==='close'||c.st==='lift'||c.st==='carry'||c.st==='wait';
  let G=K.G*c.luck*(lucky?1.7:1);if((c.st==='carry'||c.st==='wait')&&!lucky)G*=K.w;
  for(let i=0;i<3;i++){const v=clamp((c.th[i]-c.tp[i])*.95,-.02,.02);c.tp[i]=c.th[i];
    if(shut)c.th[i]=clamp(c.th[i]+v-G,-.2,.62);else{c.th[i]+=(.42-c.th[i])*.09}}
  if(shut){const m=(c.th[0]+c.th[1]+c.th[2])/3;for(let i=0;i<3;i++)c.th[i]+=(m-c.th[i])*.06} // ba ngón nối chung một trục
  if(c.st==='drop'){c.y-=2*dt;if(c.res>.006){c.rc++;c.y+=Math.min(.013,c.res*.6)}
    if(c.y<=1.33||c.rc>9){to('close');beep(180,.12,'square',.05,90)}}
  else if(c.st==='close'){if(c.t>.85){to('lift');beep(420,.08,'square',.04,620)}}
  else if(c.st==='lift'){c.y+=1.5*Math.min(1,c.t*3)*dt;if(c.y>=TOP){c.y=TOP;c.wx+=rnd(-.7,.7);c.wz+=rnd(-.7,.7);c.had=grabbed().length;if(!c.had)say('Hụt rồi! Canh lúc càng bớt lắc rồi thả xem sao.');else if(c.had>1)say('Dính hai con một lúc kìa!');beep(150,.08,'square',.04);to('carry')}}
  else if(c.st==='carry'){if(c.had&&!grabbed().length){c.had=0;say('Ôi, tuột mất rồi!');beep(500,.35,'triangle',.1,140)}
    if(Math.hypot(c.x-HOME[0],c.z-HOME[1])<.02){[c.x,c.z]=HOME;c.vx=c.vz=0;to('wait')}}
  else if(c.st==='wait'){if(c.t>.6)to('open')}
  else if(c.st==='open'&&c.t>1.5){
    if(c.won){pit[mc]=0;if(c.won>1){S.xu+=5;save();say(`Quá may! ${c.won} con một lượt, thưởng thêm 5 xu.`)}}else pit[mc]++;
    lucky=false;to('idle');
    if(pit[mc]>=4)say('Càng đang sung! Lượt này kẹp chắc hơn hẳn.');
    else if(S.xu<COST[mc])say(mc?'Chưa đủ 10 xu. Qua máy thường kiếm thêm hoặc bán bớt thú nhé.':'Hết xu rồi! Bấm nút vàng để nhận 5 xu miễn phí.')}
}
let wt;
function pop(src,n,txt,sec,ms){$('wi').src=src;$('wn').textContent=n;$('wt').textContent=txt;$('win').className=sec?'on sec':'on';clearTimeout(wt);wt=setTimeout(()=>$('win').className=sec?'sec':'',ms)}
function win(t){
  claw.won++;const sec=t.k===3||t.k===4||t.k===5;let txt;
  if(t.ve){S.ve++;txt='Đổi được 1 blind box bất kỳ!'}
  else if(t.xu){const n=20+(Math.random()*31|0);S.xu+=n;txt=`Nổ hũ, +${n} xu!`}
  else{const first=!S.got[t.n];S.got[t.n]=(S.got[t.n]|0)+1;S.bag[t.n]=(S.bag[t.n]|0)+1;S.xu+=PAY[t.k];txt=(first?'Bạn mới! ':'')+KIND[t.k]+', +'+PAY[t.k]+' xu'}
  save();ui();pop(t.src,t.n,txt,sec,sec?3800:2100);
  say(t.k===3?`Trời ơi, trúng secret ${t.n} luôn!`:claw.t&&claw.st!=='open'?`${t.n} tự lăn vào máng, hên ghê!`:`Gắp được ${t.n} rồi!`);
  tune(sec?[523,659,784,1047,784,1047,1319,1568]:t.k===2?[523,659,784,1047,1319]:[523,659,784,1047]);
  if(!calm)party(sec?160:70);spawn.push(.9);
}
function hello(){if(toys.some(t=>t.t.k===3))say('Có bé secret lấp lánh trong tủ kìa!')}
function go(){
  if(claw.st!=='idle'||tab>1)return;const c=COST[mc];
  if(S.xu<c){if(mc){say('Máy VIP cần 10 xu một lượt.');return}S.xu+=5;save();ui();say('Tặng bạn 5 xu, chơi tiếp nào!');tune([660,880]);return}
  if(claw.x<CH+.2&&claw.z>CZ-.2){say('Càng đang ở trên máng ra quà. Gạt cần tới chỗ mấy con thú trước đã.');return}
  S.xu-=c;save();nud=1;lucky=pit[mc]>=4;Object.assign(claw,{luck:rnd(.8,1.25),had:0,won:0,rc:0});say(lucky?'Càng sung, kẹp chắc nè...':'Đang thả càng...');beep(700,.25,'sawtooth',.03,300);to('drop');
}
let shake=0;
function nudge(){if(!nud||tab>1)return;nud=0;const a=rnd(0,TAU),x=Math.sin(a)*.055,z=Math.cos(a)*.055;
  for(const t of toys){t.px=t.x-x-rnd(-.035,.035);t.pz=t.z-z-rnd(-.035,.035);t.py=t.y-rnd(.02,.075)}claw.wx+=x*28;claw.wz+=z*28;shake=1;beep(95,.25,'sawtooth',.09,45);say('Rầm! Coi có con nào lăn vô máng không.');ui()}

/* ================= Dựng cảnh ================= */
const cv=$('cv'),rd=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});
rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;
const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(30,1,1,90);
const std=(c,r=.35,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...o}),flat=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const put=(g,m,x=0,y=0,z=0,p=scene,sh=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);if(sh)o.castShadow=o.receiveShadow=true;p.add(o);return o};
const box=(w,h,d)=>new THREE.BoxGeometry(w,h,d),cyl=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
function RB(w,h,d,r=.2,b=.06){const s=new THREE.Shape(),x=w/2-b,y=h/2-b;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);
  const g=new THREE.ExtrudeGeometry(s,{depth:d-2*b,bevelSize:b,bevelThickness:b,bevelSegments:4,curveSegments:8});g.translate(0,0,-(d-2*b)/2);return g}
{ // ánh phản chiếu mềm cho kim loại và nhựa bóng
  const e=new THREE.Scene();put(box(20,20,20),flat('#d9b3ae',{side:THREE.BackSide}),0,0,0,e);const L=flat('#fff');L.color.setScalar(5);put(box(8,.2,8),L,0,9,0,e);put(box(.2,7,5),L,-9,2,3,e);put(box(5,7,.2),L,3,2,9,e);put(box(20,.2,20),flat('#a04c4c'),0,-9.5,0,e);
  const p=new THREE.PMREMGenerator(rd);scene.environment=p.fromScene(e,.03).texture;p.dispose()}
scene.add(new THREE.HemisphereLight('#fff6f0','#ffb8a8',.85));
const sun=new THREE.DirectionalLight('#fff4e4',1.55);sun.position.set(-3,11,7);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-4,right:4,top:4.5,bottom:-4.5,near:2,far:22});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;sun.target.position.set(0,1,0);scene.add(sun,sun.target);
const velvet=m=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight+=diffuseColor.rgb*pow(1.-saturate(dot(normal,normalize(vViewPosition))),2.4)*.32;\n#include <opaque_fragment>')};return m};
const plush=velvet(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,envMapIntensity:.3})),shiny=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.3,envMapIntensity:.45});
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t};

// phòng
const stripes=tex(512,64,(c,w,h)=>{c.fillStyle='#f3efef';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.fillRect(0,0,w/2,h)});stripes.wrapS=THREE.RepeatWrapping;stripes.repeat.set(22,1);
const roomM=flat('#fff',{map:stripes,side:THREE.BackSide});put(new THREE.CylinderGeometry(42,42,60,60,1,true),roomM,0,10,0,scene,0);
const ground=put(new THREE.CircleGeometry(42,60),std('#f0705f',.9),0,-3.2,0);ground.rotation.x=-Math.PI/2;
const rug=put(new THREE.CircleGeometry(5.2,60),std('#d98a2b',.95),0,-3.18,0);rug.rotation.x=-Math.PI/2;

// thân máy
const white=std('#fff7f2',.22),coral=std('#f2476a',.25),chrome=std('#dfe5ee',.16,{metalness:1}),led=flat('#fff');
put(RB(4.9,3,4.9,.3),white,0,-1.62,0);put(RB(5,.24,5,.1),coral,0,-.2,0);put(RB(5,.3,5,.1),coral,0,-3,0);
const mat=tex(256,256,(c,w)=>{c.fillStyle='#8adfe0';c.fillRect(0,0,w,w);c.fillStyle='#a5eaea';for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.beginPath();c.arc(32+i*64+(j%2)*32-16,32+j*64,13,0,TAU);c.fill()}});
const matM=std('#fff',.9,{map:mat}),wallM=std('#fff',.8);put(box(4.3,.1,4.3),matM,0,-.05,0);
const hole=put(new THREE.PlaneGeometry(1.24,1.24),flat('#541127'),-1.38,.008,1.38,scene,0);hole.rotation.x=-Math.PI/2;
for(const x of[-2.17,2.17])for(const z of[-2.17,2.17]){put(RB(.3,4.75,.3,.08,.04),white,x,2.3,z);put(box(.06,4.4,.06),led,x-Math.sign(x)*.17,2.3,z-Math.sign(z)*.17,scene,0)}
const wall=tex(512,560,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#8fdcec');g.addColorStop(1,'#dff7f4');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#ffffff30';for(let i=0;i<24;i+=2){c.beginPath();c.moveTo(w/2,h*.72);c.arc(w/2,h*.72,700,i*TAU/24,(i+1)*TAU/24);c.fill()}
  c.fillStyle='#fff';for(const[x,y,s]of[[110,150,1.2],[390,95,1],[330,260,.7],[60,330,.7]])for(const[a,b,r]of[[0,0,34],[-34,10,24],[34,10,26],[62,18,15],[-60,18,14]]){c.beginPath();c.arc(x+a*s,y+b*s,r*s,0,TAU);c.fill()}
  c.fillStyle='#8ed8c0';c.beginPath();c.ellipse(110,h+40,260,170,0,0,TAU);c.fill();c.fillStyle='#6fc9b3';c.beginPath();c.ellipse(430,h+50,270,150,0,0,TAU);c.fill()});
put(box(4.2,4.5,.06),wallM,0,2.25,-2.2);
const pane=new THREE.MeshStandardMaterial({color:'#fff',transparent:true,opacity:.07,roughness:.03,envMapIntensity:2.2,depthWrite:false,side:THREE.DoubleSide});
for(const[x,z,r]of[[0,2.24,0],[-2.24,0,1],[2.24,0,1]]){const p=put(new THREE.PlaneGeometry(4.1,4.5),pane,x,2.25,z,scene,0);p.rotation.y=r*Math.PI/2;p.renderOrder=5}
const shine=put(new THREE.PlaneGeometry(4.1,4.5),flat('#fff',{transparent:true,opacity:.16,depthWrite:false,map:tex(256,280,(c,w,h)=>{c.fillStyle='#fff';for(const[a,b]of[[170,34],[218,10]]){c.beginPath();c.moveTo(a,0);c.lineTo(a+b,0);c.lineTo(a+b-150,h);c.lineTo(a-150,h);c.fill()}})}),0,2.25,2.26,scene,0);shine.renderOrder=6;
// mái và bảng hiệu
const roof=new THREE.Group();scene.add(roof);put(RB(5,.95,5,.28),coral,0,5.1,0,roof);put(RB(5.06,.1,5.06,.04,.03),led,0,4.6,0,roof,0);
let sgT='Gắp thú bông';const sg=(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='#fff7f2';c.beginPath();c.roundRect(4,4,w-8,h-8,56);c.fill();c.fillStyle='#f2476a';c.font='800 104px "Baloo 2",system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(sgT,w/2,h/2+10)};
const sign=tex(1024,160,sg);put(new THREE.PlaneGeometry(4.2,.656),flat('#fff',{map:sign,transparent:true}),0,5.1,2.53,roof,0);
document.fonts?.ready.then(()=>{try{drawWheel()}catch(e){}});document.fonts?.load('800 104px "Baloo 2"','Gắp thú').then(()=>{sg(sign.image.getContext('2d'),1024,160);sign.needsUpdate=true}).catch(()=>{});
// máng ra quà
const acr=new THREE.MeshStandardMaterial({color:'#ff6d89',transparent:true,opacity:.5,roughness:.1,depthWrite:false});
put(box(CW,WH,R-CZ+CW),acr,CH+CW/2,WH/2,(R+CZ-CW)/2,scene,0);put(box(R+CH+CW,WH,CW),acr,(-R+CH+CW)/2,WH/2,CZ-CW/2,scene,0);
put(box(CW+.03,.06,R-CZ+CW),coral,CH+CW/2,WH,(R+CZ-CW)/2);put(box(R+CH+CW,.06,CW+.03),coral,(-R+CH+CW)/2,WH,CZ-CW/2);
// cửa lấy quà, cần gạt nhỏ trên thân máy
put(RB(1.5,1.1,.1,.18,.03),coral,-1.38,-1.05,2.47);put(RB(1.24,.84,.06,.14,.02),std('#541127',.6),-1.38,-1.05,2.52);
const desk=put(RB(2.7,.2,.95,.08),white,.85,-.82,2.72);desk.rotation.x=.2;
const stick=new THREE.Group();stick.position.set(.2,-.74,2.76);scene.add(stick);put(cyl(.045,.045,.42),chrome,0,.21,0,stick);put(bit,coral,0,.46,0,stick).scale.setScalar(.15);
const btn=put(cyl(.24,.24,.14),std('#ffc935',.3),1.5,-.68,2.78);btn.rotation.x=.2;

// giàn ray và càng
for(const z of[-1.98,1.98])put(box(4.2,.09,.09),chrome,0,RAIL+.04,z);
const bar=new THREE.Group(),cart=put(RB(.62,.24,.62,.1),coral,0,RAIL-.02,0),rig=new THREE.Group();scene.add(rig);
const cable=put(cyl(.028,.028,1,10),std('#59606e',.5,{metalness:.6}),0,0,0,rig),hub=new THREE.Group();rig.add(hub);
put(cyl(.17,.26,.2,32),chrome,0,.06,0,hub);put(cyl(.27,.27,.13,32),coral,0,-.09,0,hub);put(cyl(.24,.13,.13,32),chrome,0,-.21,0,hub);
const pg=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,0],[.3,-.12],[.52,-.5],[.47,-.84],[.18,-1.14]].map(([x,y])=>new V3(x,y,0))),28,.048,10),prongs=[];
for(let i=0;i<3;i++){const a=new THREE.Group(),p=new THREE.Group();a.rotation.y=i*TAU/3+Math.PI/2;p.position.set(.12,-.1,0);a.add(p);hub.add(a);put(pg,chrome,0,0,0,p);const s=put(bit,coral,.18,-1.14,0,p);s.scale.setScalar(.075);const j=put(bit,chrome,0,0,0,p);j.scale.setScalar(.085);prongs.push(p)}
scene.add(bar);for(const x of[-.25,.25])put(box(.07,.09,3.96),chrome,x,RAIL,0,bar);
// tia ngắm
const aim=put(new THREE.RingGeometry(.2,.27,40),flat('#fff',{transparent:true,opacity:.95,depthTest:false}),0,0,0,scene,0);aim.rotation.x=-Math.PI/2;aim.renderOrder=8;
const ray=put(cyl(.016,.016,1,8),flat('#fff',{transparent:true,opacity:.6,depthWrite:false}),0,0,0,scene,0);
// lấp lánh cho bé secret
const star=tex(64,64,(c)=>{c.fillStyle='#fff';c.beginPath();for(let i=0;i<8;i++){const r=i%2?7:31,a=i/8*TAU;c.lineTo(32+Math.sin(a)*r,32+Math.cos(a)*r)}c.fill()}),sm=new THREE.PointsMaterial({map:star,size:.3,transparent:true,depthWrite:false,color:'#fff6b0'});
function sparks(){const g=new THREE.BufferGeometry(),p=[];for(let i=0;i<9;i++){const a=i/9*TAU;p.push(Math.sin(a)*1.35,Math.sin(i*2.3)*.8+.4,Math.cos(a)*1.35)}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const o=new THREE.Points(g,sm);o.name='sp';return o}
// pháo giấy
const PM=160,paper=new THREE.InstancedMesh(new THREE.PlaneGeometry(.13,.08),flat('#fff',{side:THREE.DoubleSide}),PM),bits=[],m4=new THREE.Matrix4(),one=new V3(1,1,1),pv=new V3();paper.frustumCulled=false;paper.count=0;scene.add(paper);
for(let i=0;i<PM;i++)paper.setColorAt(i,new THREE.Color(['#ffc935','#f2476a','#fff','#0b9fae'][i%4]));
function party(n){bits.length=0;for(let i=0;i<n;i++)bits.push({x:rnd(-1,1),y:rnd(1,3),z:3.2,vx:rnd(-3,3),vy:rnd(2,7),vz:rnd(0,1.5),a:rnd(0,6),t:rnd(1.2,2.6)})}

const open=()=>document.querySelector('dialog[open]');
/* ================= Đổi giao diện giữa hai máy ================= */
const wallV=tex(512,560,(c,w,h)=>{for(let i=0;i<16;i++){const g=c.createLinearGradient(i*32,0,i*32+32,0);g.addColorStop(0,'#a51f3c');g.addColorStop(.5,'#e04a5f');g.addColorStop(1,'#a51f3c');c.fillStyle=g;c.fillRect(i*32,0,33,h)}
  c.fillStyle='#ffd86b';for(let i=0;i<8;i++){c.beginPath();c.arc(32+i*64,0,36,0,Math.PI);c.fill()}for(let i=0;i<14;i++){const x=(i*137)%w,y=110+(i*83)%300,r=i%3?7:12;c.beginPath();for(let k=0;k<10;k++){const q=k%2?r*.45:r,a=k/10*TAU;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.fill()}});
const plate=put(cyl(DISC[2],DISC[2],.03,56),[std('#ffd86b',.3,{metalness:.5}),std('#fff',.6,{map:tex(256,256,(c,w)=>{for(let i=0;i<16;i++){c.fillStyle=i%2?'#ffe9b0':'#1c9aa0';c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w,i*TAU/16,(i+1)*TAU/16);c.fill()}c.fillStyle='#e04a5f';c.beginPath();c.arc(w/2,w/2,30,0,TAU);c.fill()})}),coral],DISC[0],.005,DISC[1]);
const TH=[{b:'#fff7f2',m:'#f2476a',me:0,room:'#ffa196',gr:'#f0705f',ru:'#d98a2b',ac:'#ff6d89',wall,sign:'Gắp thú bông',css:'#ff9a8f',led:.96,mat:'#ffffff'},
 {b:'#0d6d73',m:'#f3b93a',me:.65,room:'#23898b',gr:'#125e63',ru:'#b8354a',ac:'#ffd35c',wall:wallV,sign:'Máy VIP',css:'#23898b',led:.12,mat:'#e8b0b4'}];
function dress(i){const h=TH[i];white.color.set(h.b);coral.color.set(h.m);coral.metalness=h.me;roomM.color.set(h.room);ground.material.color.set(h.gr);rug.material.color.set(h.ru);acr.color.set(h.ac);wallM.map=h.wall;matM.color.set(h.mat);plate.visible=i===1;sgT=h.sign;sg(sign.image.getContext('2d'),1024,160);sign.needsUpdate=true;document.body.style.background=h.css}
function machine(i){if(i===mc&&toys.length)return;for(const t of toys)scene.remove(t.m);if(toys.length)store[mc]=toys;mc=i;toys=store[i]||[];spawn=[];
  if(store[i])for(const t of toys)scene.add(t.m);else{fill();for(let k=0;k<(i?500:700);k++)step()}
  dress(i);Object.assign(claw,{x:HOME[0],z:HOME[1],y:TOP,vx:0,vz:0,ax:0,az:0,wx:0,wz:0,st:'idle'})}
function fill(y0=.5){const p=[],N=mc?20:28;for(let l=0;l<3;l++)for(let i=0;i<4;i++)for(let j=0;j<4;j++){const g=mc?1.0:.96,x=-1.45+i*g,z=-1.45+j*g;if(!(x<-.3&&z>.3)&&x<1.55&&z<1.55)p.push([x+rnd(-.05,.05),y0+l*(g+.02),z+rnd(-.05,.05)])}p.slice(0,N).forEach(a=>make(...a))}

/* ================= Gian hàng blind box ================= */
const shop=new THREE.Scene();shop.environment=scene.environment;shop.add(new THREE.HemisphereLight('#fff8ee','#ffc98a',.5));
const sl=new THREE.DirectionalLight('#fff4e0',.75);sl.position.set(-3,8,9);sl.castShadow=true;sl.shadow.mapSize.set(1024,1024);Object.assign(sl.shadow.camera,{left:-5,right:5,top:5,bottom:-4,near:2,far:22});sl.shadow.bias=-.0006;sl.shadow.normalBias=.02;shop.add(sl);
const wood=std('#d98f4e',.6),wood2=std('#b86f36',.6);
put(new THREE.PlaneGeometry(60,40),std('#f5bf55',.95),0,6,-1.6,shop);const sfl=put(new THREE.PlaneGeometry(60,30),std('#ef9a5a',.9),0,-1.6,6,shop),FL=[new THREE.Color('#ef9a5a'),new THREE.Color('#5a2438')];sfl.rotation.x=-Math.PI/2;
put(RB(6,5.3,.2,.2),std('#fff0cf',.8),0,1.7,-1.1,shop);
for(const y of[-.45,1.75])put(RB(6,.16,1.7,.06),wood,0,y,-.45,shop);for(const x of[-2.95,2.95])put(RB(.18,5.4,1.5,.07),wood2,x,1.7,-.45,shop);
for(let i=0;i<8;i++){const a=put(RB(.735,.1,1.35,.04,.03),std(i%2?'#fff':'#f2476a',.6),-2.57+i*.735,4.5,.1,shop);a.rotation.x=.45;const e=put(cyl(.367,.367,.1,24),a.material,-2.57+i*.735,4.2,.72,shop);e.rotation.x=Math.PI/2}
const bx=[];let sel=0,un=null;
const stage=new THREE.Group();stage.position.set(0,1.75,2.4);stage.visible=false;shop.add(stage);
const veil=put(new THREE.PlaneGeometry(60,60),flat('#4a1430',{transparent:true,opacity:0,depthWrite:false}),0,2,1.2,shop,0);veil.visible=false;
const halo=put(new THREE.CircleGeometry(2.6,48),flat('#ffe48f',{transparent:true,opacity:.9,map:tex(256,256,(c,w)=>{for(let i=0;i<20;i+=2){c.fillStyle='#fff';c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w/2,i*TAU/20,(i+1)*TAU/20);c.fill()}})}),0,1.9,1.5,shop,0);halo.visible=false;
function crate(s,e=-1){ // hộp giấy có nắp
  const g=new THREE.Group(),front=new THREE.CanvasTexture(frontC(s,e)),[k1,k2]=bxC(s,e),side=std(k1,.45),fm=std("#fff",.6,{map:front,envMapIntensity:.45});
  put(box(1.2,1.4,.85),[side,side,side,side,fm,side],0,0,0,g);front.colorSpace=THREE.SRGBColorSpace;const lid=put(RB(1.28,.16,.93,.05,.03),std(k2,.4),0,.77,0,g);const bow=new THREE.Group();lid.add(bow);const bm=std(k1,.35);for(const q of[-1,1]){const l=put(bit,bm,q*.17,.17,0,bow);l.scale.set(.18,.1,.09);l.rotation.z=q*.5}put(bit,bm,0,.14,0,bow).scale.setScalar(.07);
  g.userData={lid,front};return g}
const disp=[];
function showcase(s){ // hộp trưng bày: thấy ngay nhân vật bên trong
  const g=new THREE.Group(),sm=std(s.c,.4,{envMapIntensity:.4}),lm=std(s.c2,.5,{envMapIntensity:.35}),W_=1.62,H_=1.72,D_=1.0;
  put(RB(W_,.4,D_,.07,.04),sm,0,-H_/2+.2,0,g);put(RB(W_,.16,D_,.06,.03),sm,0,H_/2-.08,0,g);for(const x of[-1,1])put(RB(.12,H_-.3,D_,.04,.03),sm,x*(W_/2-.06),.06,0,g);put(box(W_-.1,H_-.3,.05),flat('#fff',{map:tex(128,128,(c,w)=>{c.fillStyle=s.c2;c.fillRect(0,0,w,w);c.fillStyle='#ffffff77';for(let i=0;i<14;i+=2){c.beginPath();c.moveTo(w/2,w*.55);c.arc(w/2,w*.55,w,i*TAU/14,(i+1)*TAU/14);c.fill()}})}),0,.06,-D_/2+.05,g,0);put(cyl(.52,.56,.07,28),lm,0,-.42,.02,g);
  const m=new THREE.Mesh(s.f[0].geo,plush);m.castShadow=true;const bb=new THREE.Box3().setFromObject(m),h=bb.max.y-bb.min.y,w=bb.max.x-bb.min.x,k=Math.min(1.06/h,1.3/w);m.scale.setScalar(k);m.position.set(0,-.38-bb.min.y*k,.05);g.add(m);
  const pn=put(new THREE.PlaneGeometry(W_-.24,H_-.62),pane,0,.12,D_/2-.02,g,0);pn.renderOrder=5;
  const t=tex(384,96,()=>{}),dr=()=>{const c=t.image.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,384,96);c.fillStyle=s.c;c.textAlign='center';c.textBaseline='middle';let z=62;do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=2}while(c.measureText(s.n).width>356);c.fillText(s.n,192,53);t.needsUpdate=true};dr();document.fonts?.ready.then(dr);put(new THREE.PlaneGeometry(1.46,.32),flat('#fff',{map:t}),0,-H_/2+.2,D_/2+.012,g,0);
  g.userData={m};return g}
function buildShop(){BOX.forEach((s,i)=>{const g=showcase(s);g.position.set((i%6%3-1)*1.86,i%6<3?2.72:.5,-.2);g.userData.i=i;shop.add(g);bx.push(g)})}
const NK=[[0,'Thường'],[1,'Hiếm'],[2,'Siêu hiếm'],[4,'VIP']];
const own=k=>T.concat(VIP).filter(t=>t.k===k).reduce((a,t)=>a+(S.bag[t.n]|0),0);
const cost=s=>Math.round(s.lk*10)*500;
function shopUI(){const s=BOX[sel];$('sn').textContent=s.n;$('sd').textContent=s.d;$('sf').innerHTML=s.f.map(t=>`<span class="${S.got[t.n]?'':'no'}"><img src="${t.src}" alt="${S.got[t.n]?t.n:'Chưa có'}"></span>`).join('');
  const kinds=T.concat(VIP).filter(t=>s.need[t.k]&&S.bag[t.n]).length;
  $('sc').innerHTML=NK.filter(([k])=>s.need[k]).map(([k,n])=>`<span class="${own(k)>=s.need[k]?'ok':''}">${s.need[k]} ${n.toLowerCase().replace('vip','VIP')} (có ${own(k)})</span>`).join('')+`<span class="${kinds>=s.v?'ok':''}">Từ ${s.v} loài khác nhau</span>`;
  $('dp').textContent=`Đổi ${VN(cost(s))} điểm`;$('dp').disabled=S.dm<cost(s);ptsUI();$('tk').hidden=!(S.ve+S.vx+S.vg+S.vk);$('tk').textContent=S.vk?`Dùng vé kim cương (${S.vk})`:S.vg?`Dùng vé đá quý (${S.vg})`:S.vx?`Dùng vé mắt xịn (${S.vx})`:`Dùng vé vàng (${S.ve})`;document.querySelectorAll('#pgs button').forEach((b,i)=>b.setAttribute('aria-pressed',i===(sel/6|0)))}
const choose=i=>{sel=(i+BOX.length)%BOX.length;bx[sel].userData.hop=1;beep(600,.06,'sine',.06,800);shopUI()};
/* ================= Bé blind box: dựng theo loại mắt ================= */
const TH_={};
/* viên đá nhiều mặt, mỗi mặt một sắc nên nhìn lấp lánh ở mọi góc */
const cut=pal=>{const p=[],c=[],q=new THREE.Color(),N=8,R=(k,r,z)=>[Math.sin(k/N*TAU)*r,Math.cos(k/N*TAU)*r,z];let n=0;
  const tri=(a,b,d,k)=>{p.push(...a,...b,...d);q.set(pal[k%pal.length]);for(let i=0;i<3;i++)c.push(q.r,q.g,q.b)};
  for(let i=0;i<N;i++){const a=R(i,.46,.55),b=R(i+1,.46,.55),m=R(i+.5,.78,.36),o=R(i,1,.08),u=R(i+1,1,.08);tri([0,0,.56],b,a,i*3+1);tri(a,b,m,i*5+2);tri(a,m,o,i*2);tri(b,u,m,i*2+3);tri(m,u,o,i*3+4)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));return g},
GG={10:cut(['#2fe08a','#0a7a42','#12b264','#9dffce','#065a30','#0f9d58','#54f0a4']),5:cut(['#ff2d55','#b3001f','#e8002e','#ff7d95','#8a0018','#d10029','#ff4a6a']),6:cut(['#ffffff','#8fd0f5','#d3f0ff','#4f9fd6','#b5e2fb','#f2fbff','#6fb8e6']),7:cut(['#ff4d6d','#ff9a3d','#ffe14d','#4fd17a','#36b8f0','#7a6bff','#e05cff'])},GEM=new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide});
function figure(t,v){
  if(!t.g[v]){EYEV=v;const b=new Khuon();b.w=SH[t.sh];t.f(b);EYEV=0;t.g[v]=b.done()}
  const m=new THREE.Mesh(t.g[v],shiny);m.castShadow=true;
  if(isGem(v))for(const[x,y,z]of t.ey){const n=new V3(x,y,Math.sqrt(1-x*x-y*y)),p=n.clone();if(SH[t.sh])SH[t.sh](p);const g=new THREE.Mesh(GG[v],GEM);g.position.copy(p).multiplyScalar(1.03);g.quaternion.setFromUnitVectors(new V3(0,0,1),n);g.scale.setScalar(.172*z);m.add(g);const h=new THREE.Mesh(bit,glint);h.position.copy(p).multiplyScalar(1.09).add(new V3(-.05*z,.06*z,.02));h.scale.setScalar(.026*z);m.add(h)}
  return m}
const glint=flat('#fff');let rt,rtb;
const thumb=(t,v)=>t.th[v]||(t.th[v]=shot(figure(t,v),1));
function shot(f,rot,raw){ // chụp ảnh nhỏ vào bộ nhớ phụ, không đụng tới màn hình đang chơi
  const Z=200;if(!rt){rt=new THREE.WebGLRenderTarget(Z,Z,{samples:4});rtb=new Uint8Array(Z*Z*4)}
  const{s,c,m}=TH_;if(rot)f.rotation.copy(m.rotation);m.visible=false;s.add(f);const pr=rd.getRenderTarget();rd.setRenderTarget(rt);rd.clear();rd.render(s,c);rd.readRenderTargetPixels(rt,0,0,Z,Z,rtb);rd.setRenderTarget(pr);s.remove(f);m.visible=true;
  const k=document.createElement('canvas');k.width=k.height=Z;const x=k.getContext('2d'),d=x.createImageData(Z,Z);
  for(let j=0;j<Z;j++)for(let i=0;i<Z;i++){const a=((Z-1-j)*Z+i)*4,b=(j*Z+i)*4,A=rtb[a+3];for(let q=0;q<3;q++){const l=A?Math.min(1,rtb[a+q]/A):0;d.data[b+q]=255*(l<=.0031308?l*12.92:1.055*Math.pow(l,1/2.4)-.055)}d.data[b+3]=A}
  x.putImageData(d,0,0);return raw?k:k.toDataURL()}
const odds=(lk,min=0)=>{const w=EYE.map((e,v)=>e.o<min?0:e.w*(e.o>2?lk:1)),s=w.reduce((a,b)=>a+b,0);return w.map(x=>x/s)};
const rollEye=(lk,min=0)=>{let r=Math.random();const w=odds(lk,min);for(const v of EO)if((r-=w[v])<0)return v;return EO[min]};
function rates(){const s=BOX[sel],w=odds(s.lk),t=s.f.find(x=>S.got[x.n])||s.f[0];$('h2e').textContent='Tỉ lệ hộp '+s.n;$('ep').textContent=`Ba bé đầu ra đều nhau, mỗi bé 30%, bé secret 10%. Mắt được bốc riêng theo bảng dưới đây. Hộp càng khó đổi thì mắt hiếm càng dễ ra.`;
  $('eg').innerHTML=EO.map(v=>[EYE[v],v]).map(([e,v])=>`<li><img src="${thumb(t,v)}" alt=""><span style="color:${e.c}">${e.n}</span><small>${(w[v]*100).toFixed(1).replace('.',',')}%</small></li>`).join('');$('de').showModal()}

/* ================= Khay thú: đổi hộp, bán, đổi lượt quay ================= */
let tray={},md=0;const PTS=[1,2,5,0,8],WN=[3,10,25];
const pool=()=>T.concat(VIP).filter(t=>S.bag[t.n]&&(md===0?BOX[sel].need[t.k]:SELL[t.k]));
const cntK=k=>pool().filter(t=>t.k===k).reduce((a,t)=>a+(tray[t.n]|0),0),pts=()=>pool().reduce((a,t)=>a+(tray[t.n]|0)*PTS[t.k],0);
function openTray(m){md=m;tray={};$('h2t').textContent=['Đổi lấy hộp '+BOX[sel].n,'Bán thú lấy xu','Đổi thú lấy lượt quay'][m];
  $('tp').textContent=['Chọn thú để đổi. Thú đổi rồi vẫn còn dấu trong bộ sưu tập. Bé secret thì được giữ lại, không đem đổi.','Thường 1 xu, hiếm 3, siêu hiếm 8, VIP 12. Thú bán rồi vẫn còn dấu trong bộ sưu tập.',`Thường 1 điểm, hiếm 2, siêu hiếm 5, VIP 8. Cần ${WN[wt_]} điểm cho một lượt.`][m];$('ta').textContent=m===1?'Chọn hết con trùng':'Chọn giúp tui';trayUI();$('dt').showModal()}
function trayUI(){const l=pool(),s=BOX[sel];
  $('tg').innerHTML=l.map(t=>{const n=tray[t.n]|0;return `<li class="${n?'on':''}"><img src="${t.src}" alt=""><i>${n}/${S.bag[t.n]}</i>${t.n}<small>${KIND[t.k]}${md===1?', '+SELL[t.k]+' xu':md===2?', '+PTS[t.k]+' điểm':''}</small><div class="st"><button data-n="${t.n}" data-d="-1" aria-label="Bớt ${t.n}">−</button><button data-n="${t.n}" data-d="1" aria-label="Thêm ${t.n}">+</button></div></li>`}).join('')||'<li style="grid-column:1/-1;padding:24px 12px">Chưa có con nào hợp. Ra máy gắp thêm vài con rồi quay lại nhé.</li>';
  if(md===1){const x=l.reduce((a,t)=>a+(tray[t.n]|0)*SELL[t.k],0);$('tc').innerHTML='';$('tb').textContent=x?`Bán, nhận ${x} xu`:'Chưa chọn con nào';$('tb').disabled=!x}
  else if(md===2){const p=pts(),ok=p>=WN[wt_];$('tc').innerHTML=`<span class="${ok?'ok':''}">${p}/${WN[wt_]} điểm</span>`;$('tb').textContent='Quay luôn!';$('tb').disabled=!ok}
  else{const v=l.filter(t=>tray[t.n]).length;let ok=v>=s.v;$('tc').innerHTML=NK.filter(([k])=>s.need[k]).map(([k,n])=>{const c=cntK(k),y=c>=s.need[k];ok=ok&&y;return `<span class="${y?'ok':''}">${n} ${c}/${s.need[k]}</span>`}).join('')+`<span class="${v>=s.v?'ok':''}">Loài khác nhau ${v}/${s.v}</span>`;$('tb').textContent='Đổi lấy hộp';$('tb').disabled=!ok}}
$('tg').onclick=e=>{const b=e.target.closest('button');if(!b)return;const t=BY[b.dataset.n],d=+b.dataset.d,n=tray[t.n]|0;if(d>0&&(md===0&&cntK(t.k)>=BOX[sel].need[t.k]||md===2&&pts()>=WN[wt_]))return;tray[t.n]=clamp(n+d,0,S.bag[t.n]);const y=$('dt').scrollTop;trayUI();$('dt').scrollTop=y;$('tg').querySelector(`[data-n="${t.n}"][data-d="${d}"]`)?.focus({preventScroll:true})};
$('ta').onclick=()=>{tray={};const l=pool().sort((a,b)=>S.bag[b.n]-S.bag[a.n]);
  if(md===1)for(const t of l)tray[t.n]=Math.max(0,S.bag[t.n]-1);
  else if(md===2){l.sort((a,b)=>a.k-b.k||S.bag[b.n]-S.bag[a.n]);for(const keep of[1,0])for(const t of l)while(pts()<WN[wt_]&&(tray[t.n]|0)<S.bag[t.n]-keep)tray[t.n]=(tray[t.n]|0)+1}
  else for(const[k]of NK){let n=BOX[sel].need[k]|0;const q=l.filter(t=>t.k===k);while(n>0){let g=0;for(const t of q)if(n>0&&(tray[t.n]|0)<S.bag[t.n]){tray[t.n]=(tray[t.n]|0)+1;n--;g=1}if(!g)break}}trayUI()};
$('tb').onclick=()=>{let x=0;for(const n in tray)if(tray[n]){x+=tray[n]*SELL[BY[n].k];S.bag[n]-=tray[n];if(!S.bag[n])delete S.bag[n]}
  $('dt').close();if(md===1){S.xu+=x;tune([660,880,1100]);save();ui();shopUI()}else if(md===2){save();spinWheel()}else unbox()};
/* ================= Màn mở hộp ================= */
function unbox(min=0,fe=-1){const s=BOX[sel],t=s.f[Math.random()<.1?3:Math.random()*3|0],v=fe<0?rollEye(s.lk,min):fe,e=S.eyes[t.n]=S.eyes[t.n]||Z12(),first=!S.got[t.n],nw=!e[v];
  S.got[t.n]=(S.got[t.n]|0)+1;e[v]++;(S.eb[t.n]=S.eb[t.n]||Z12())[v]++;if(!nw)S.xu+=5;if(S.room.length<10&&!S.room.some(([a,q])=>a===t.n&&q===v)){S.room.push([t.n,v]);roomSync()}save();ui();
  stage.clear();const b=crate(s,fe),f=figure(t,-1);f.scale.setScalar(.001);stage.add(b,f);un={t,v,b,f,fe,first,nw,n:0,ph:0,q:0,k:0,z:0};stage.visible=veil.visible=true;$('sp').hidden=true;$('ub').hidden=false;$('ub').className='sheet';$('un').textContent='Hộp '+s.n;$('ut').textContent=(fe>=0?`Hộp này chắc chắn là ${EYE[fe].n.toLowerCase()}. `:min===9?'Vé kim cương: chắc chắn mắt kim cương trở lên. ':min===7?'Vé đá quý: chắc chắn mắt ruby trở lên. ':min?'Vé mắt xịn: chắc chắn từ mắt nước trở lên. ':'')+'Chạm vào hộp để lắc thử.';$('uo').textContent='Lắc hộp';$('uo').disabled=false;$('uo').focus({preventScroll:true})}
function poke(){if(!un)return;
  if(un.ph===3){if(un.q<.8)return;const bk=un.back;un=null;stage.visible=veil.visible=halo.visible=false;$('ub').hidden=true;$('sp').hidden=false;if(bk){area(8);khoUI('');if(tot8())$('d8').showModal();return}shopUI();return}
  if(un.ph===2){if(un.q>.7)wake();return}if(un.ph)return;
  un.n++;un.k=1;beep(200+un.n*90,.1,'square',.06,140);if(un.n===1)$('ut').textContent='Nghe lục cục... Lắc thêm cái nữa!';else if(un.n===2){$('ut').textContent='Nắp hộp lung lay rồi!';$('uo').textContent='Mở hộp'}
  else{un.ph=1;un.q=0;$('uo').disabled=true;tune([392,523,659])}}
function reveal(){const t=un.t,sec=t.k===7;un.ph=2;un.q=0;halo.visible=true;halo.material.color.set(sec?'#ffd23b':BOX[t.box].c2);$('uo').disabled=false;$('uo').textContent='Đánh thức bé';$('un').textContent=t.n;$('ut').textContent=(sec?'Bé SECRET luôn, tỉ lệ chỉ 10%! ':'')+'Bé đang ngủ. Mở mắt ra sẽ là mắt gì đây?';tune(sec?[523,659,784,1047,1319]:[523,659,784])}
function wake(){const{t,v}=un,E=EYE[v],p=odds(BOX[t.box].lk)[v]*100;stage.remove(un.f);const f=figure(t,v);f.scale.copy(un.f.scale);f.position.copy(un.f.position);f.quaternion.copy(un.f.quaternion);if(luxE(v)||t.k===7)f.add(sparks());un.f=f;stage.add(f);un.ph=3;un.q=0;un.z=1;
  halo.material.color.set(['#ffffff','#bfe8ff','#8fdcff','#ffd53b','#ff8fae','#ff3355','#bfeaff','#ff9df0','#cbbcff','#ffd98a','#7dffb8','#b58cff'][v]);$('ub').className='sheet v'+v;$('uo').textContent='Cất lên kệ';$('un').textContent=`${t.n}, ${E.n.toLowerCase()}`;
  $('ut').textContent=(un.fe>=0&&luxE(v)?'Siêu phẩm! ':luxE(v)?`Siêu phẩm! Mắt này chỉ ra ${p.toFixed(1).replace('.',',')}%. `:un.first?'Bé mới toanh cho bộ sưu tập. ':un.nw?'Kiểu mắt mới của bé này. ':'')+(un.nw?`Bé này đã gom ${eyesOf(t).filter(x=>x).length}/12 mắt.`:'Trùng cả bé lẫn mắt, tặng lại bạn 5 xu.');
  tune(luxE(v)?[523,659,784,1047,1319,1568,2093]:E.o>2?[523,659,784,1047,1319]:[659,784,1047]);if(!calm){party(luxE(v)?160:50+E.o*14);for(const b of bits){b.z=3.6;b.y=rnd(1.2,2.6)}}}
function drawShop(dt){
  bx.forEach((g,i)=>{const u=g.userData;g.visible=(i/6|0)===(sel/6|0);u.hop=Math.max(0,(u.hop||0)-dt*2);const on=i===sel;u.s=lerp(u.s||1,on?1.06:.97,Math.min(1,dt*9));g.scale.setScalar(u.s);g.position.z=lerp(g.position.z,on?.22:-.2,Math.min(1,dt*9));g.position.y=(i%6<3?2.72:.5)+Math.sin(u.hop*Math.PI)*.18;g.rotation.y=on?Math.sin(clock*1.6)*.12:0;u.m.rotation.y=on?Math.sin(clock*1.9)*.5:0});
  if(un){un.q+=dt;un.k=Math.max(0,un.k-dt*2.2);un.z=Math.max(0,un.z-dt*1.6);const b=un.b,lid=b.userData.lid;veil.material.opacity=Math.min(.72,veil.material.opacity+dt*2);
    b.scale.setScalar(1.45);b.rotation.z=Math.sin(un.k*26)*un.k*.22;b.rotation.y=Math.sin(clock)*.2;b.position.y=Math.abs(Math.sin(un.k*13))*un.k*.25;lid.position.y=.72+(un.ph?0:un.n*.03);
    if(un.ph===1){const q=un.q;lid.position.y=.78+q*4;lid.rotation.z=q*3;lid.position.x=q*1.5;if(q>.55)reveal()}
    if(un.ph>1){lid.visible=false;const q=un.ph===3||calm?1:Math.min(1,un.q/.7),e=1-Math.pow(1-q,3),br=un.ph===2?Math.sin(clock*2.2)*.02:0;un.f.scale.set(.92*e*(1+br),.92*e*(1-br+un.z*Math.sin(un.z*18)*.16),.92*e*(1+br)).addScalar(.001);un.f.position.set(0,lerp(.2,.15,e)+un.z*Math.abs(Math.sin(un.z*6))*.35,lerp(0,1.1,e));un.f.rotation.y=(un.ph===3?Math.sin(clock*1.3)*.4:0)+(1-e)*9;b.scale.setScalar(1.45*(1-e*.999));halo.rotation.z=clock*(un.ph===3&&luxE(un.v)?1.1:.35);const s=un.f.getObjectByName('sp');if(s)s.rotation.y=clock}}
  else veil.material.opacity=0;
  sfl.material.color.lerpColors(FL[0],FL[1],veil.material.opacity/.72);
}
/* ================= Vòng quay may mắn: ô rộng bao nhiêu là tỉ lệ bấy nhiêu ================= */
const PZ=[
 [['10 xu',20,{xu:10}],['2 thú thường',14,{k:0,x:2}],['20 xu',14,{xu:20}],['Quay lại',10,{re:1}],['Thú hiếm',16,{k:1}],['Blind box',12,{ve:1}],['Thú siêu hiếm',6,{k:2}],['Nội thất',5,{f:1}],['100 xu',3,{xu:100}]],
 [['30 xu',14,{xu:30}],['Blind box',20,{ve:1}],['Thú VIP',14,{k:4}],['2 blind box',12,{ve:2}],['Hộp mắt xịn',12,{vx:1}],['Nội thất xịn',10,{f:2}],['2 siêu hiếm',10,{k:2,x:2}],['Bé secret',5,{k:3}],['Nổ hũ 300 xu',3,{xu:300}]],
 [['Hộp mắt xịn',24,{vx:1}],['3 blind box',20,{ve:3}],['2 thú VIP',16,{k:4,x:2}],['Đồ huyền thoại',14,{f:3}],['Bé secret',12,{k:3}],['Hộp đá quý',9,{vg:1}],['Nổ hũ 500 xu',5,{xu:500}]]];
const WC=[['#ff6b8a','#ffd34d','#3fb7c9','#ffffff','#ff9a4a','#8fd14f','#b06be0','#5a7bf0','#e8304f'],['#ffcf45','#e8304f','#1c9aa0','#ffe9a8','#ff7fa8','#8fd14f','#3fb7ea','#7d57cf','#4a1430'],['#3f63d8','#ffcf45','#e8304f','#7d57cf','#ff8fc0','#19b0a4','#4a1430']],WNM=['Vòng Vui','Vòng Vàng','Vòng Huyền Thoại'],WTX=['Trúng blind box 12%, còn có nội thất và 100 xu.','Blind box 44%, nội thất cao cấp, bé secret và nổ hũ 300 xu.','Ô nào cũng xịn: đồ huyền thoại, hộp đá quý, nổ hũ 500 xu.'];
const whl=new THREE.Scene();whl.environment=scene.environment;whl.add(new THREE.HemisphereLight('#fff','#9fd4f5',.5));
const wl=new THREE.DirectionalLight('#fff6e6',.8);wl.position.set(-3,8,9);wl.castShadow=true;wl.shadow.mapSize.set(1024,1024);Object.assign(wl.shadow.camera,{left:-5,right:5,top:6,bottom:-4,near:2,far:24});wl.shadow.bias=-.0006;wl.shadow.normalBias=.02;whl.add(wl);
const rays=tex(512,512,(c,w)=>{c.fillStyle='#4db4e6';c.fillRect(0,0,w,w);c.fillStyle='#67c3ee';for(let i=0;i<24;i+=2){c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w,i*TAU/24,(i+1)*TAU/24);c.fill()}});
put(new THREE.PlaneGeometry(46,46),flat('#fff',{map:rays}),0,2.6,-2,whl,0);{const f=put(new THREE.PlaneGeometry(60,30),std('#2f86bd',.9),0,-1.3,8,whl);f.rotation.x=-Math.PI/2}
const gold=std('#f3b93a',.25,{metalness:.7}),disk=new THREE.Group();disk.position.set(0,2.5,0);whl.add(disk);
const wfm=[0,1,2].map(()=>flat('#fff')),face=put(new THREE.CircleGeometry(2.3,96),wfm[0],0,0,.16,disk,0);put(cyl(2.42,2.42,.28,72),coral,0,0,0,disk).rotation.x=Math.PI/2;put(new THREE.TorusGeometry(2.38,.11,14,72),gold,0,0,.14,disk);
for(let i=0;i<24;i++)put(bit,gold,Math.cos(i/24*TAU)*2.16,Math.sin(i/24*TAU)*2.16,.24,disk).scale.setScalar(.065);
put(cyl(.36,.42,.24,40),gold,0,0,.26,disk).rotation.x=Math.PI/2;put(bit,std('#f2476a',.25),0,0,.4,disk).scale.set(.2,.2,.14);
for(const s of[-1,1]){const l=put(RB(.3,4.6,.3,.1),white,s*1.05,.75,-.45,whl);l.rotation.z=s*.32}put(RB(4.2,.4,1.6,.12),gold,0,-1.15,-.3,whl);
const flap=new THREE.Group();flap.position.set(0,5.22,.42);whl.add(flap);{const k=put(cone,std('#f2476a',.3),0,-.3,0,flap);k.scale.set(.2,.62,.1);k.rotation.z=Math.PI;put(bit,gold,0,0,.05,flap).scale.setScalar(.17)}
const bulb=[flat('#fff3b0'),flat('#f2476a')];for(let i=0;i<28;i++){const a=(i+.5)/28*TAU;put(bit,bulb[i%2],Math.cos(a)*2.85,2.5+Math.sin(a)*2.85,-.35,whl,0).scale.setScalar(.12)}put(new THREE.TorusGeometry(2.85,.2,12,72),std('#4a1430',.5),0,2.5,-.5,whl);
let wt_=0,sp=null,rot=0,flk=0;
function drawWheel(){PZ.forEach((l,q)=>{const m=wfm[q];m.map?.dispose();m.map=tex(1024,1024,(c,w)=>{let a=0;l.forEach(([n,p],i)=>{const b=a+p/100*TAU;c.fillStyle=WC[q][i];c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w/2,-b,-a);c.fill();c.strokeStyle='#fff';c.lineWidth=5;c.stroke();
    c.save();c.translate(w/2,w/2);c.rotate(-(a+b)/2);const dark=['#ffffff','#ffd34d','#ffcf45','#ffe9a8','#8fd14f'].includes(WC[q][i]);c.fillStyle=dark?'#4a1430':'#fff';let z=p<5?34:p<9?42:50;c.textAlign='right';c.textBaseline='middle';do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=2}while(c.measureText(n).width>w*.3);c.fillText(n,w/2-62,3);c.restore();a=b})});m.needsUpdate=true})}
function wheelUI(t){$('wh').textContent=`${WNM[wt_]} (${WN[wt_]} điểm)`;if(t)$('wx').textContent=t;document.querySelectorAll('#wv button').forEach((b,i)=>{b.setAttribute('aria-pressed',i===wt_);b.disabled=!!sp});face.material=wfm[wt_];
  $('wg').disabled=!!sp;$('wg').textContent=sp?'Đang quay...':S.fs[wt_]?'Quay miễn phí':'Đổi thú để quay';$('wo').hidden=!!sp||!(S.ve+S.vx+S.vg+S.vk);$('wo').textContent=`Qua mở hộp (${S.ve+S.vx+S.vg+S.vk} vé)`}
function spinWheel(){if(sp)return;const l=PZ[wt_];let u=Math.random(),a=0,i=0;for(;i<l.length-1&&u*100>=a+l[i][1];i++)a+=l[i][1];
  const f=clamp((u*100-a)/l[i][1],.06,.94),phi=(a+f*l[i][1])/100*TAU,end=Math.PI/2-phi,base=rot%TAU;let d=(end-base)%TAU;if(d>0)d-=TAU;
  sp={i,s:base,d:d-TAU*(5+(Math.random()*2|0)),t:0,T:calm?.6:5.6};rot=base;beep(300,.2,'triangle',.1,700);wheelUI('Quay nào, quay nào...')}
function prize(){const[n,p,g]=PZ[wt_][sp.i];sp=null;let m,src;
  if(g.re){S.fs[wt_]++;m='Được quay thêm một lượt miễn phí!'}
  else if(g.xu){S.xu+=g.xu;m=g.xu>=100?`NỔ HŨ! Nhận ${g.xu} xu!`:`Nhận ${g.xu} xu!`;src=BY['Túi xu'].src}
  else if(g.ve){S.ve+=g.ve;m=`Trúng ${g.ve} blind box! Qua gian hàng chọn hộp nào cũng được.`;src=BY['Vé vàng'].src}
  else if(g.vx){S.vx+=g.vx;m='Trúng hộp mắt xịn! Mở ra chắc chắn từ mắt nước trở lên.';src=BY['Vé vàng'].src}
  else if(g.vg){S.vg+=g.vg;m='Trúng hộp đá quý! Mở ra chắc chắn mắt ruby trở lên.';src=BY['Vé vàng'].src}
  else if(g.f){const l=ITEM.filter(i=>i.mk&&i.tr===g.f),it=l[Math.random()*l.length|0];gainF(it);m=`Trúng ${it.n}! Đồ đã vào kho trong phòng.`;src=ithumb(it)}
  else{const l=T.concat(VIP).filter(t=>t.k===g.k),q=[...Array(g.x||1)].map(()=>l[Math.random()*l.length|0]);for(const t of q){S.got[t.n]=(S.got[t.n]|0)+1;S.bag[t.n]=(S.bag[t.n]|0)+1}m=`Trúng ${q.map(t=>t.n).join(' và ')}!`;src=q[0].src}
  save();ui();wheelUI(m);if(src)pop(src,n,m,p<=10||wt_>1,2600);const big=p<=10||wt_>1;tune(big?[523,659,784,1047,784,1047,1319,1568]:[523,659,784]);if(!calm)party(big?160:50)}
function drawWh(dt){
  if(sp){sp.t+=dt;const q=Math.min(1,sp.t/sp.T),o=rot;rot=sp.s+sp.d*(1-Math.pow(1-q,3.4));if(Math.floor(o/TAU*24)!==Math.floor(rot/TAU*24)){flk=.55;beep(1100,.025,'square',.03)}if(q>=1)prize()}
  flk*=Math.exp(-dt*14);flap.rotation.z=flk;disk.rotation.z=rot;const b=sp?clock*9|0:clock*2|0;bulb[b%2].color.set('#fff3b0');bulb[(b+1)%2].color.set('#f2476a')}
function camWheel(top,t){const bot=$('wp').offsetHeight,ah=Math.max(150,H-top-bot-6),d=Math.max(6.7/(2*t)*H/ah,6.5/(2*t*camera.aspect))+.5;camera.position.set(0,2.5,d);camera.lookAt(0,2.35,0);camera.setViewOffset(W,H,0,(bot-top)/2,W,H)}
$('wv').onclick=e=>{const b=e.target.closest('button');if(b&&!sp){wt_=+b.dataset.w;wheelUI(WTX[wt_])}};
$('wg').onclick=()=>{if(sp)return;if(S.fs[wt_]){S.fs[wt_]--;save();spinWheel()}else openTray(2)};$('wo').onclick=()=>area(2);

/* ================= Đồ đạc trong nhà ================= */
const FMAT={},Q=(c,r=.55,o)=>FMAT[c+r+(o?JSON.stringify(o):'')]||(FMAT[c+r+(o?JSON.stringify(o):'')]=std(c,r,{envMapIntensity:.45,...o})),GLW=c=>flat(c);
const rnd8=(n,r=2)=>Math.round(n*10**r)/10**r;
const P3=(g,geo,m,x,y,z,sc)=>{const o=put(geo,m,x,y,z,g);if(sc)o.scale.set(...sc);return o};
const nearK=(o,n,R=9)=>kids.filter(k=>!k.rd&&k!==held).map(k=>[Math.hypot(k.p.x-o.x,k.p.z-o.z),k]).filter(a=>a[0]<R).sort((a,b)=>a[0]-b[0]).slice(0,n).map(a=>a[1]);
const ride=(o,k,i,t)=>{k.rd={o,i,t};k.sv+=2},wpos=(o,x,y,z,v)=>{const a=o.r*Math.PI/2,c=Math.cos(a),s=Math.sin(a);return v.set(o.x+x*c+z*s,y,o.z-x*s+z*c)},loc=(o,p,v)=>{const a=o.r*Math.PI/2,c=Math.cos(a),s=Math.sin(a),x=p.x-o.x,z=p.z-o.z;return v.set(x*c-z*s,p.y,x*s+z*c)};
const SONG=[523,523,784,784,880,880,784,0,698,698,659,659,587,587,523,0],TUNE2=[659,784,880,784,1047,880,784,659,587,659,784,659,587,523,587,0];
let night=false,party_=0;
const pics=[c=>{c.fillStyle='#ffd9a0';c.fillRect(0,0,128,96);c.fillStyle='#ff8a5a';c.beginPath();c.arc(64,52,22,0,TAU);c.fill();c.fillStyle='#4aa3cf';c.fillRect(0,58,128,40)},c=>{c.fillStyle='#bfe6ff';c.fillRect(0,0,128,96);c.fillStyle='#6cbf5a';c.beginPath();c.arc(30,110,50,0,TAU);c.arc(100,112,44,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(60,30,12,0,TAU);c.arc(76,32,10,0,TAU);c.fill()},c=>{c.fillStyle='#ffd0e0';c.fillRect(0,0,128,96);for(let i=0;i<6;i++){c.fillStyle='#f2476a';c.beginPath();c.arc(64+Math.cos(i*1.047)*20,48+Math.sin(i*1.047)*20,13,0,TAU);c.fill()}c.fillStyle='#ffd54a';c.beginPath();c.arc(64,48,12,0,TAU);c.fill()},c=>{c.fillStyle='#2b2f6b';c.fillRect(0,0,128,96);c.fillStyle='#ffe27a';for(let i=0;i<16;i++)c.fillRect((i*47)%124,(i*31)%90,3,3);c.beginPath();c.arc(92,30,15,0,TAU);c.fill()}].map(f=>({f,t:null}));
const pic=i=>pics[i].t||(pics[i].t=tex(128,96,pics[i].f));
/* id, tên, hạng 1-3, giá điểm, mô tả, b: khối va chạm, wall: treo tường */
const ITEM=[
{id:'sofa',n:'Sofa cam',tr:1,p:5,d:'Nệm nhún nhẹ',b:[[-1.15,1.15,0,.96,-.55,.57],[-1.15,1.15,0,1.7,-.62,-.24]],mk(g){P3(g,RB(2.3,.75,1.15,.16),Q('#f58a6c',.8),0,.42,0);P3(g,RB(2.3,1.1,.36,.16),Q('#f58a6c',.8),0,1.15,-.41);for(const x of[-.52,.52])P3(g,RB(.98,.2,.8,.08),Q('#ffb08f',.8),x,.86,.13)}},
{id:'bat',n:'Bạt nhún',tr:1,p:6,d:'Đáp trúng là bay vù',mk(g){P3(g,cyl(.85,.85,.05,40),Q('#3a4a8c'),0,.32,0);P3(g,new THREE.TorusGeometry(.85,.1,12,48),Q('#ffd34d',.5),0,.32,0).rotation.x=Math.PI/2;for(let i=0;i<4;i++){const a=(i+.5)/4*TAU;P3(g,cyl(.05,.05,.32),chrome,Math.cos(a)*.75,.16,Math.sin(a)*.75)}},st(o){for(const k of kids){const q=Math.hypot(k.p.x-o.x,k.p.z-o.z);if(!k.rd&&q<.85&&k.p.y<.32+KR&&k.p.y>.2){k.p.y=.32+KR;if(k.u.y<.2&&k!==held){k.u.y=moon?4.5:rnd(8,10);k.u.x+=rnd(-1.2,1.2);k.u.z+=rnd(-1,1);k.sv+=3;beep(260,.18,'sine',.1,620)}}}}},
{id:'luoi',n:'Ghế lười',tr:1,p:3,d:'Mềm xèo, rớt vô là lún',b:[[-.55,.55,0,.5,-.5,.5]],mk(g,o){o.m=P3(g,bit,Q('#7fc4e8',.9),0,.36,0,[.85,.5,.78]);o.m2=P3(g,bit,Q('#96d3f2',.9),0,.7,-.42,[.62,.42,.36])},hit(o){o.q=1},st(o,h){o.q=Math.max(0,(o.q||0)-h*2);o.m.scale.set(.85+o.q*.14,.5-Math.sin(o.q*9)*o.q*.16,.78+o.q*.14)}},
{id:'cay',n:'Cây cảnh',tr:1,p:3,d:'Chạm vào là lá rung',b:[[-.26,.26,0,.55,-.26,.26]],mk(g,o){P3(g,cyl(.32,.24,.5),Q('#e8835a',.8),0,.25,0);o.m=new THREE.Group();o.m.position.y=.5;g.add(o.m);P3(o.m,cyl(.05,.07,.7),Q('#9a6b42',.8),0,.35,0);for(let i=0;i<7;i++){const a=i/7*TAU,l=P3(o.m,bit,Q(i%2?'#4fae57':'#6cc56a',.7),Math.sin(a)*.32,.72+(i%3)*.16,Math.cos(a)*.32,[.34,.13,.2]);l.rotation.set(0,a+1.57,.5)}P3(o.m,bit,Q('#6cc56a',.7),0,1.2,0,[.22,.34,.22])},tap(o){o.q=1;beep(500,.15,'triangle',.05,300)},hit(o){o.q=1},st(o,h){o.q=Math.max(0,(o.q||0)-h*1.1);o.m.rotation.z=Math.sin(o.q*22)*o.q*.22}},
{id:'den',n:'Đèn ngủ',tr:1,p:4,d:'Bật tắt đèn cả phòng',b:[[-.2,.2,0,1.9,-.2,.2]],mk(g,o){P3(g,cyl(.3,.34,.1),Q('#fff3d6'),0,.05,0);P3(g,cyl(.04,.04,1.5),Q('#d8a24a',.3),0,.8,0);o.sm=std('#ffe6a0',.6,{emissive:'#ffb84a',emissiveIntensity:.15});P3(g,cyl(.26,.44,.5,28),o.sm,0,1.7,0)},tap(o){night=!night;beep(night?300:600,.08,'square',.04)},st(o){o.sm.emissiveIntensity=night?1.3:.15}},
{id:'ban',n:'Bàn trà',tr:1,p:3,d:'Có bình trà nóng',b:[[-.65,.65,0,.55,-.45,.45]],mk(g){P3(g,RB(1.3,.12,.9,.05),Q('#d99a5c',.5),0,.5,0);for(const x of[-.5,.5])for(const z of[-.32,.32])P3(g,cyl(.05,.05,.46),Q('#b87a40',.6),x,.23,z);P3(g,bit,Q('#7fd0c4',.3),-.15,.72,0,[.2,.17,.2]);P3(g,bit,Q('#ffd54a',.3),-.15,.9,0,[.05,.05,.05]);for(const x of[.2,.42])P3(g,cyl(.09,.06,.12),Q('#fff',.3),x,.62,.12)}},
{id:'ke',n:'Kệ sách',tr:1,p:4,d:'Đầy truyện tranh',b:[[-.7,.7,0,1.8,-.22,.22]],mk(g){P3(g,RB(1.4,1.8,.1,.06),Q('#c98a55',.7),0,.92,-.17);for(const y of[.06,.62,1.2,1.78])P3(g,RB(1.4,.08,.44,.03),Q('#d99a5c',.6),0,y,0);for(const x of[-.68,.68])P3(g,RB(.08,1.8,.44,.03),Q('#d99a5c',.6),x,.92,0);const c=['#f2476a','#ffc935','#3fb7c9','#8fd14f','#b06be0','#ff9a4a'];for(let r=0;r<3;r++)for(let i=0;i<7;i++)if((i+r*3)%8)P3(g,box(.12,.34+((i*7+r)%3)*.05,.28),Q(c[(i+r*2)%6],.7),-.52+i*.17,.28+r*.57,.02)}},
{id:'bong',n:'Chùm bóng bay',tr:1,p:4,d:'Chạm vào kêu chíp chíp',b:[[-.12,.12,0,.2,-.12,.12]],mk(g,o){P3(g,bit,Q('#f2476a'),0,.12,0,[.16,.14,.16]);o.m=[];['#ff6b8a','#ffd34d','#5ec5e8','#8fd98a','#c79bff'].forEach((c,i)=>{const a=i/5*TAU,h=new THREE.Group();h.position.y=.2;g.add(h);P3(h,bit,Q(c,.15),Math.sin(a)*.34,1.75+(i%2)*.35,Math.cos(a)*.28,[.29,.35,.29]);const s=P3(h,cyl(.01,.01,1.5,5),Q('#fff'),Math.sin(a)*.17,.8,Math.cos(a)*.14);s.rotation.set(Math.cos(a)*.18,0,-Math.sin(a)*.22);o.m.push(h)})},tap(o){o.q=1.6;beep(900+Math.random()*500,.09,'sine',.09,1500)},st(o,h){o.q=Math.max(.16,(o.q||.16)-h*.9);o.m.forEach((m,i)=>{m.rotation.z=Math.sin(clock*2.2+i)*.12*o.q*1.6;m.rotation.x=Math.cos(clock*1.9+i*2)*.1*o.q*1.6})}},
{id:'tham',n:'Thảm cầu vồng',tr:1,p:3,d:'Trải dưới sàn',mk(g){['#ff8a8f','#ffb870','#ffe07a','#9be0a0','#8fcdf5'].forEach((c,i)=>P3(g,cyl(1.3-i*.24,1.3-i*.24,.02,48),Q(c,.95),0,.02+i*.008,0))}},
{id:'goi',n:'Chồng gối',tr:1,p:3,d:'Êm lắm, nhảy lên thử đi',b:[[-.5,.5,0,.75,-.42,.42]],mk(g,o){o.m=['#ffb3c9','#ffe08a','#a9dcf5'].map((c,i)=>{const p=P3(g,RB(1.05-i*.1,.26,.85-i*.08,.13),Q(c,.9),(i%2)*.06,.14+i*.25,0);p.rotation.y=i*.25;return p})},hit(o){o.q=1},st(o,h){o.q=Math.max(0,(o.q||0)-h*2.4);o.m.forEach((p,i)=>p.scale.y=1-Math.sin(o.q*8)*o.q*.35)}},
{id:'tranh',n:'Tranh treo',tr:1,p:3,wall:1,d:'Chạm để đổi tranh',mk(g,o){P3(g,RB(1.2,.95,.08,.05),Q('#fff7ea'),0,0,0);o.i=0;o.f=flat('#fff',{map:pic(0)});P3(g,new THREE.PlaneGeometry(1,.75),o.f,0,0,.06)},tap(o){o.i=(o.i+1)%4;o.f.map=pic(o.i);beep(700,.06,'sine',.06)}},
{id:'dongho',n:'Đồng hồ',tr:1,p:4,wall:1,d:'Chỉ đúng giờ thật',mk(g,o){const c=P3(g,cyl(.5,.5,.1,40),Q('#f2476a',.4),0,0,0);c.rotation.x=Math.PI/2;const f=P3(g,cyl(.42,.42,.12,40),Q('#fff'),0,0,0);f.rotation.x=Math.PI/2;for(let i=0;i<12;i++)P3(g,bit,Q('#4a1430'),Math.sin(i/12*TAU)*.34,Math.cos(i/12*TAU)*.34,.065,[.022,.022,.01]);const H_=(l,w,c)=>{const h=new THREE.Group();h.position.z=.075;g.add(h);P3(h,box(w,l,.015),Q(c),0,l/2,0);return h};o.a=H_(.2,.045,'#4a1430');o.c=H_(.3,.03,'#4a1430')},st(o){const d=new Date(),m=d.getMinutes()+d.getSeconds()/60;o.a.rotation.z=-(d.getHours()%12+m/60)/12*TAU;o.c.rotation.z=-m/60*TAU}},
{id:'tivi',n:'Ti vi hoạt hình',tr:2,p:12,d:'Chạm để chuyển kênh',b:[[-.75,.75,0,1.6,-.25,.25]],mk(g,o){P3(g,RB(1.5,.45,.5,.08),Q('#c98a55',.6),0,.23,0);P3(g,RB(1.45,1.02,.32,.14),Q('#5ec5c0',.4),0,1.02,0);o.i=0;o.c=document.createElement('canvas');o.c.width=128;o.c.height=88;o.tx=new THREE.CanvasTexture(o.c);o.tx.colorSpace=THREE.SRGBColorSpace;P3(g,new THREE.PlaneGeometry(1.12,.76),flat('#fff',{map:o.tx}),0,1.03,.17);for(const s of[-1,1]){const a=P3(g,cyl(.015,.015,.5,6),chrome,s*.16,1.72,0);a.rotation.z=-s*.45}},tap(o){o.i=(o.i+1)%3;beep(1200,.05,'square',.04)},st(o,h){o.t=(o.t||0)-h;if(o.t>0)return;o.t=.12;const c=o.c.getContext('2d'),t=clock;
  if(o.i===0){c.fillStyle='#8fd8ff';c.fillRect(0,0,128,88);c.fillStyle='#7ccf6a';c.fillRect(0,64,128,24);const x=(t*30)%160-16,y=52-Math.abs(Math.sin(t*5))*22;c.fillStyle='#ffd23b';c.beginPath();c.arc(x,y,12,0,TAU);c.fill();c.fillStyle='#35161f';c.fillRect(x+1,y-4,3,4);c.fillRect(x+7,y-4,3,4)}
  else if(o.i===1){c.fillStyle='#2b2f6b';c.fillRect(0,0,128,88);for(let i=0;i<20;i++){c.fillStyle='#fff';c.fillRect((i*37-t*(20+i%3*20))%128+((i*37-t*(20+i%3*20))%128<0?128:0),(i*23)%88,3,3)}c.fillStyle='#ff6b8a';const y=44+Math.sin(t*2)*14;c.beginPath();c.moveTo(80,y);c.lineTo(48,y-10);c.lineTo(48,y+10);c.fill();c.fillStyle='#ffd23b';c.fillRect(38-(t*20%6),y-4,10,8)}
  else for(let i=0;i<8;i++){c.fillStyle=`hsl(${(i*45+t*120)%360},90%,65%)`;c.fillRect(i*16,0,16,88)}o.tx.needsUpdate=true}},
{id:'loa',n:'Loa nhảy',tr:2,p:14,d:'Mở nhạc, cả phòng nhún theo',b:[[-.45,.45,0,1.3,-.35,.35]],mk(g,o){P3(g,RB(.9,1.3,.7,.12),Q('#7d57cf',.5),0,.66,0);o.m=[[.92,.2],[.42,.31]].map(([y,r])=>{const c=P3(g,cyl(r,r*.8,.1,28),Q('#33254f',.6),0,y,.35);c.rotation.x=Math.PI/2;P3(g,bit,Q('#ffc935',.4),0,y,.41,[r*.4,r*.4,.06]);return c})},tap(o){o.on=!o.on;o.t=0;o.i=0;if(!o.on)bubT=0},st(o,h){if(!o.on){o.m.forEach(m=>m.scale.setScalar(1));return}o.t-=h;o.m.forEach(m=>m.scale.setScalar(1+Math.max(0,o.t)*.8));if(o.t<=0){o.t=.26;const s=(o.i>>4)%2?SONG:TUNE2,f=s[o.i%16];if(f){beep(f,.22,'triangle',.08);if(o.i%2===0)beep(f/4,.2,'sine',.09)}if(o.i%2===0)for(const k of kids)if(!k.rd&&k!==held&&Math.abs(k.u.y)<1){k.u.y=moon?1.2:rnd(2.4,3.6);k.w.y+=rnd(-5,5);k.w.z+=rnd(-3,3)}o.i++}}},
{id:'piano',n:'Đàn piano sàn',tr:2,p:14,d:'Bé lăn tới đâu kêu tới đó',b:[[-1.26,1.26,0,.14,-.5,.5]],mk(g,o){P3(g,RB(2.6,.1,1.1,.04),Q('#f2476a',.5),0,.05,0);o.m=[...Array(8)].map((_,i)=>P3(g,box(.29,.06,.9),std('#fffdf6',.4,{envMapIntensity:.4,emissive:`hsl(${i*42},90%,55%)`,emissiveIntensity:0}),-1.08+i*.309,.12,.02));o.l=Array(8).fill(0)},play(o,i){if(i<0||i>7)return;o.l[i]=1;beep([523,587,659,698,784,880,988,1047][i],.35,'triangle',.13)},tap(o){[0,2,4,7].forEach((i,k)=>{o.l[i]=1;beep([523,659,784,1047][k],.3,'triangle',.12,undefined,k*.12)})},st(o,h){for(const k of kids){loc(o,k.p,vC);const on=!k.rd&&Math.abs(vC.x)<1.24&&Math.abs(vC.z)<.6&&k.p.y<.14+KR+.05,i=on?Math.floor((vC.x+1.235)/.309):-1;if(on&&i!==k.pk){k.pk=i;this.play(o,i)}else if(!on)k.pk=-1}o.m.forEach((m,i)=>{o.l[i]=Math.max(0,o.l[i]-h*2.5);m.material.emissiveIntensity=o.l[i]*.8;m.position.y=.12-o.l[i]*.03})}},
{id:'beca',n:'Bể cá',tr:2,p:14,d:'Chạm để cho cá ăn',b:[[-.7,.7,0,1.35,-.35,.35]],mk(g,o){P3(g,RB(1.4,.5,.7,.08),Q('#fff3d6'),0,.25,0);const w=P3(g,box(1.3,.8,.6),std('#6cc8f0',.1,{transparent:true,opacity:.35,depthWrite:false}),0,.92,0);w.castShadow=false;w.renderOrder=4;P3(g,RB(1.4,.08,.7,.03),Q('#5ec5c0'),0,1.34,0);P3(g,box(1.28,.08,.58),Q('#ffdf9a',.9),0,.55,0);for(const x of[-.4,.35]){const p=P3(g,cone,Q('#5fc07a',.7),x,.78,-.1,[.08,.45,.08])}o.m=['#ff7a3d','#ffd23b','#ff6fa8'].map(c=>{const f=new THREE.Group();g.add(f);P3(f,bit,Q(c,.4),0,0,0,[.12,.09,.06]);P3(f,cone,Q(c,.4),-.14,0,0,[.07,.12,.03]).rotation.z=-1.57;P3(f,bit,Q('#35161f'),.07,.02,.055,[.015,.02,.01]);return f})},tap(o){o.q=3;beep(800,.12,'sine',.07,400)},st(o,h){o.q=Math.max(0,(o.q||0)-h);o.p=(o.p||0)+h*(o.q?3.2:1);o.m.forEach((f,i)=>{const a=o.p*(.8+i*.23)+i*2;f.position.set(Math.sin(a)*.46,.86+Math.sin(o.p*1.3+i*2)*.12+(o.q?.1:0),Math.cos(a)*.14);f.rotation.y=Math.cos(a)>0?0:Math.PI})}},
{id:'leu',n:'Lều trại',tr:2,p:12,d:'Góc ngủ bí mật',b:[[-.95,.95,0,1.5,-.8,-.62]],mk(g){for(const s of[-1,1]){const p=P3(g,RB(.06,1.95,1.6,.02),Q(s>0?'#ffc935':'#ffdb7a',.9),s*.5,.85,0);p.rotation.z=s*.53}const k=new THREE.Shape();k.moveTo(-.98,0);k.lineTo(.98,0);k.lineTo(0,1.68);const b=P3(g,new THREE.ShapeGeometry(k),Q('#ffb52e',.9,{side:2}),0,0,-.74);P3(g,RB(1.7,.08,1.4,.04),Q('#8fcdf5',.95),0,.05,0);P3(g,bit,Q('#f2476a'),0,1.75,.78,[.09,.09,.09]);for(let i=0;i<7;i++)P3(g,bit,GLW(['#ff8a8f','#fff3b0','#9be0a0'][i%3]),(i-3)*.27,1.62-Math.abs(i-3)*.47,.82,[.055,.055,.055])}},
{id:'xichdu',n:'Xích đu',tr:2,p:16,d:'Chạm là bé gần nhất leo lên đu',b:[],mk(g,o){for(const x of[-.85,.85])for(const z of[-.5,.5]){const l=P3(g,cyl(.055,.055,2.6,10),Q('#3fb7c9',.4),x,1.2,z*.55);l.rotation.x=-z*.42}const t=P3(g,cyl(.06,.06,1.9,10),Q('#ffc935',.4),0,2.4,0);t.rotation.z=1.57;o.m=new THREE.Group();o.m.position.y=2.4;g.add(o.m);for(const x of[-.42,.42])P3(o.m,cyl(.02,.02,1.75,6),chrome,x,-.87,0);P3(o.m,RB(1.0,.1,.55,.04),Q('#f2476a',.5),0,-1.75,0)},tap(o){o.v=(o.v||0)+3.1;const k=nearK(o,1)[0];if(k&&!kids.some(q=>q.rd?.o===o))ride(o,k,0,7);beep(420,.2,'sine',.07,700)},st(o,h){o.a=o.a||0;o.v=((o.v||0)-Math.sin(o.a)*9*h)*(1-.22*h);o.a=clamp(o.a+o.v*h,-1.25,1.25);o.m.rotation.x=-o.a},pos(o,i,v){return wpos(o,0,2.4-Math.cos(o.a)*1.7+KR,Math.sin(o.a)*1.7*1,v)}},
{id:'truot',n:'Cầu trượt',tr:2,p:16,d:'Chạm là bé leo lên trượt xuống',b:[[-1.45,-.95,0,1.62,-.5,.5]],mk(g){const s=P3(g,RB(2.55,.1,.95,.04),Q('#ff7fa8',.25),.12,.86,0);s.rotation.z=-.62;for(const z of[-.5,.5]){const r=P3(g,RB(2.6,.26,.07,.03),Q('#ffc935',.4),.12,.95,z);r.rotation.z=-.62}P3(g,RB(.55,.1,1,.04),Q('#3fb7c9',.4),-1.2,1.58,0);for(const z of[-.42,.42]){P3(g,cyl(.05,.05,1.6),Q('#3fb7c9',.4),-1.42,.8,z);P3(g,cyl(.05,.05,1.6),Q('#3fb7c9',.4),-.98,.8,z)}for(let i=0;i<5;i++)P3(g,box(.06,.06,.85),Q('#fff'),-1.44,.25+i*.3,0)},tap(o){const k=nearK(o,1)[0];if(!k)return;wpos(o,-.98,1.68+KR,0,k.p);k.u.set(0,0,0);wpos({...o,x:0,z:0},1.6,0,0,vC);k.u.set(vC.x,.5,vC.z);bub(k,'Wheee!');beep(400,.5,'sine',.08,1100)},st(o){for(const k of kids){if(k.rd)continue;loc(o,k.p,vC);if(vC.x<-.98||vC.x>1.25||Math.abs(vC.z)>.62)continue;const nx=.581,ny=.814,d=(vC.x-.12)*nx+(vC.y-.92)*ny;if(d<KR&&d>-.35){wpos({r:o.r,x:0,z:0},nx,ny,0,nn);bump(k,nn,KR-d,.15)}}}},
{id:'daychien',n:'Dây đèn',tr:2,p:10,wall:1,d:'Chớp tắt đủ màu',mk(g,o){o.m=[];for(let i=0;i<11;i++){const x=(i-5)*.3,y=-Math.cos((i-5)/5*1.2)*.32;const m=GLW('#fff');P3(g,bit,m,x,y,.06,[.08,.1,.08]);o.m.push(m)}},tap(o){o.i=((o.i||0)+1)%3;beep(800,.06,'sine',.06)},st(o){o.m.forEach((m,i)=>{const q=o.i||0,on=q===2?1:q===1?(i+(clock*6|0))%3===0:Math.sin(clock*3+i)>-.2;m.color.setHSL((i*.13+(q===2?clock*.2:0))%1,.95,on?.65:.32)})}},
{id:'hobong',n:'Nhà bóng',tr:2,p:18,d:'Thả mấy bé vô lặn ngụp',b:[[-1.1,1.1,0,.5,.72,.86],[-1.1,1.1,0,.5,-.86,-.72],[-1.12,-.98,0,.5,-.86,.86],[.98,1.12,0,.5,-.86,.86]],mk(g,o){for(const[x,z,w,d]of[[0,.79,2.24,.16],[0,-.79,2.24,.16],[-1.05,0,.16,1.7],[1.05,0,.16,1.7]])P3(g,RB(w,.5,d,.06),Q(w>1?'#5ec5e8':'#ff7fa8',.6),x,.26,z);const c=['#ff6b8a','#ffd34d','#5ec5e8','#8fd98a','#c79bff'];o.m=[];for(let i=0;i<5;i++){const s=new THREE.InstancedMesh(bit,Q(c[i],.4),13);s.castShadow=false;s.receiveShadow=true;g.add(s);o.m.push(s)}o.p=[...Array(65)].map((_,i)=>[rnd(-.88,.88),.12+(i%3)*.12,rnd(-.6,.6),0]);o.q=1},hit(o){o.q=1},st(o,h){for(const k of kids){loc(o,k.p,vC);if(!k.rd&&Math.abs(vC.x)<.95&&Math.abs(vC.z)<.7&&vC.y<1){k.u.multiplyScalar(1-3*h);if(k.p.y<.72)k.u.y+=20*h;if(k.u.lengthSq()>.6)for(const b of o.p)if(Math.hypot(b[0]-vC.x,b[2]-vC.z)<.6)b[3]=Math.min(1,b[3]+h*9)}}o.f=(o.f||0)+1;if(o.f%2)return;o.p.forEach((b,i)=>{b[3]=Math.max(0,b[3]-h*3);m4.makeScale(.125,.125,.125).setPosition(b[0],b[1]+Math.abs(Math.sin(clock*11+i))*b[3]*.35,b[2]);o.m[i%5].setMatrixAt(i/5|0,m4)});o.m.forEach(s=>s.instanceMatrix.needsUpdate=true)}},
{id:'quat',n:'Quạt bay',tr:3,p:38,d:'Bay lơ lửng trên luồng gió',b:[[-.55,.55,0,.3,-.55,.55]],mk(g,o){P3(g,cyl(.75,.85,.28,36),Q('#7d57cf',.4),0,.14,0);o.m=new THREE.Group();o.m.position.y=.3;g.add(o.m);for(let i=0;i<4;i++){const b=P3(o.m,RB(.6,.03,.22,.02),Q('#ffe27a',.3),0,0,0);b.rotation.y=i*TAU/4;b.position.set(Math.cos(i*TAU/4)*.32,0,-Math.sin(i*TAU/4)*.32)}o.w=[0,1,2].map(()=>{const r=P3(g,new THREE.TorusGeometry(.5,.025,8,32),flat('#fff',{transparent:true,opacity:.6}),0,.5,0);r.rotation.x=1.57;r.castShadow=false;return r});o.on=true},tap(o){o.on=!o.on;beep(o.on?200:500,.4,'sawtooth',.04,o.on?500:150)},st(o,h){o.s=lerp(o.s||0,o.on?1:0,h*3);o.m.rotation.y+=h*26*o.s;o.w.forEach((r,i)=>{const q=(clock*.6+i/3)%1;r.position.y=.4+q*2.8;r.scale.setScalar(.7+q*.7);r.material.opacity=(1-q)*.6*o.s});if(o.on)for(const k of kids){const dx=k.p.x-o.x,dz=k.p.z-o.z;if(k.rd||k===held||Math.hypot(dx,dz)>1||k.p.y>4)continue;k.u.y+=(moon?7:34)*(1-k.p.y/4.2)*h;k.u.y*=1-1.2*h;k.u.x-=dx*5*h;k.u.z-=dz*5*h;k.w.y+=5*h}}},
{id:'disco',n:'Đèn disco',tr:3,p:40,d:'Bật tiệc cho cả phòng',b:[[-.3,.3,0,2.2,-.3,.3]],mk(g,o){P3(g,cyl(.36,.42,.12,32),Q('#33254f',.3),0,.06,0);P3(g,cyl(.05,.05,1.7),chrome,0,.95,0);const G_=new THREE.IcosahedronGeometry(.42,1),c=[];for(let i=0;i<G_.attributes.position.count/3;i++){const q=new THREE.Color().setHSL((i*.137)%1,i%3?.25:.85,.75);for(let k=0;k<3;k++)c.push(q.r,q.g,q.b)}G_.setAttribute('color',new THREE.Float32BufferAttribute(c,3));o.m=P3(g,G_,new THREE.MeshBasicMaterial({vertexColors:true}),0,2.15,0);o.d=[...Array(10)].map((_,i)=>{const s=P3(g,new THREE.CircleGeometry(.26,20),flat(`hsl(${i*36},95%,65%)`,{transparent:true,opacity:0,depthWrite:false}),0,.05,0);s.rotation.x=-1.57;s.castShadow=false;return s})},tap(o){o.t=o.t>0?0:9;if(o.t){party_=9;night=true}else{party_=0;night=false}},st(o,h){const on=(o.t=Math.max(0,(o.t||0)-h))>0;if(!on&&o.was){night=false}o.was=on;o.m.rotation.y+=h*(on?4:.5);o.d.forEach((s,i)=>{const a=clock*(1.1+i*.07)+i*2.1,r=.9+Math.sin(clock*.9+i)*.8;s.position.set(Math.cos(a)*r*1.6,.045+i*.002,Math.sin(a)*r);s.material.opacity=on?.75:0});if(on){o.k=(o.k||0)-h;if(o.k<=0){o.k=.24;o.i=((o.i||0)+1)%16;const f=TUNE2[o.i];if(f)beep(f*1.0,.18,'square',.03);if(o.i%2===0)beep(110,.12,'sine',.14,60);if(o.i%4===0)for(const k of kids)if(!k.rd&&k!==held){k.u.y=moon?1.5:rnd(3,5);k.w.set(rnd(-4,4),rnd(-9,9),rnd(-4,4))}}}}},
{id:'cong',n:'Cổng dịch chuyển',tr:3,p:42,d:'Đặt hai cái là đi qua đi lại',mk(g,o){const t=P3(g,new THREE.TorusGeometry(.62,.1,14,48),Q('#7d57cf',.25),0,.1,0);t.rotation.x=1.57;o.f=[0,1,2].map(i=>{const d=P3(g,new THREE.CircleGeometry(.58-i*.17,40),flat(['#8f7bf0','#62d5f5','#fff'][i],{transparent:true,opacity:.85}),0,.07+i*.012,0);d.rotation.x=-1.57;d.castShadow=false;return d});for(let i=0;i<6;i++)P3(g,bit,Q('#ffd54a',.3),Math.cos(i/6*TAU)*.62,.17,Math.sin(i/6*TAU)*.62,[.07,.07,.07])},st(o,h){o.f.forEach((d,i)=>d.scale.setScalar(1+Math.sin(clock*3+i*1.3)*.09));for(const k of kids){k.cd=Math.max(0,(k.cd||0)-h/Math.max(1,furn.filter(f=>f.it.id==='cong').length));if(k.rd||k===held||k.cd||k.p.y>KR+.25||Math.hypot(k.p.x-o.x,k.p.z-o.z)>.5)continue;const l=furn.filter(f=>f.it.id==='cong'&&f!==o),q=l[Math.random()*l.length|0];if(q)k.p.set(q.x,KR+.4,q.z);else k.p.set(rnd(-2,2),RY-1,rnd(-1,2));k.u.set(rnd(-2,2),q?6:0,rnd(-1.5,1.5));k.w.y=14;k.cd=1.6;k.sv+=4;bub(k,'Vèo!');beep(300,.35,'sine',.12,1500)}}},
{id:'tau',n:'Tàu lửa',tr:3,p:45,d:'Chạm là hai bé được lên tàu',mk(g,o){const r=P3(g,new THREE.TorusGeometry(1.25,.035,6,64),chrome,0,.05,0);r.rotation.x=1.57;const r2=P3(g,new THREE.TorusGeometry(1.0,.035,6,64),chrome,0,.05,0);r2.rotation.x=1.57;for(let i=0;i<22;i++){const a=i/22*TAU,s=P3(g,box(.4,.04,.09),Q('#a86c3c',.8),Math.cos(a)*1.125,.03,-Math.sin(a)*1.125);s.rotation.y=a}
  o.m=[0,1,2].map(i=>{const c=new THREE.Group();g.add(c);if(!i){P3(c,RB(.42,.3,.62,.08),Q('#e5344a',.35),0,.3,0);const b=P3(c,cyl(.17,.17,.45,20),Q('#e5344a',.35),0,.45,.22);b.rotation.x=1.57;P3(c,RB(.42,.42,.28,.06),Q('#ffc935',.4),0,.6,-.2);P3(c,cyl(.09,.06,.25),Q('#33303c',.4),0,.7,.32);P3(c,bit,Q('#fff3b0'),0,.45,.47,[.08,.08,.05])}else{P3(c,RB(.46,.26,.6,.07),Q(i>1?'#5ec5e8':'#8fd98a',.4),0,.28,0)}for(const x of[-.22,.22])for(const z of[-.18,.18]){const w=P3(c,cyl(.1,.1,.06,16),Q('#33303c',.5),x,.12,z);w.rotation.z=1.57}return c});o.a=0;o.s=.7},tap(o){o.q=8;nearK(o,2).forEach((k,i)=>{if(!kids.some(x=>x.rd?.o===o&&x.rd.i===i+1))ride(o,k,i+1,8)});beep(880,.18,'square',.05);beep(1100,.35,'square',.05,1100,.2)},st(o,h){o.q=Math.max(0,(o.q||0)-h);o.s=lerp(o.s,o.q?2.3:.7,h*1.5);o.a+=o.s*h;o.m.forEach((c,i)=>{const a=o.a-i*.62;c.position.set(Math.cos(a)*1.125,0,-Math.sin(a)*1.125);c.rotation.y=a+Math.PI;wpos(o,c.position.x,.4,c.position.z,vC);for(const k of kids){if(k.rd||k===held)continue;nn.copy(k.p).sub(vC);const d=nn.length();if(d<KR+.3&&d>.001){bump(k,nn.divideScalar(d),KR+.3-d,.4);k.u.addScaledVector(nn,2.4*h*30*.3)}}})},pos(o,i,v){const c=o.m[i].position;return wpos(o,c.x,.42+KR,c.z,v)}},
{id:'tenlua',n:'Tên lửa',tr:3,p:45,d:'Đếm ngược rồi bay cái vèo',b:[[-.5,.5,0,.16,-.5,.5]],mk(g,o){P3(g,cyl(.6,.7,.16,32),Q('#5a6478',.5),0,.08,0);o.m=new THREE.Group();o.m.position.y=.2;g.add(o.m);P3(o.m,cyl(.26,.32,1.0,28),Q('#fff7f2',.3),0,.65,0);P3(o.m,cone,Q('#e5344a',.3),0,1.42,0,[.27,.55,.27]);P3(o.m,bit,Q('#62c5f5',.15),0,.85,.24,[.13,.13,.07]);for(let i=0;i<3;i++){const a=i*TAU/3,f=P3(o.m,RB(.32,.45,.06,.05),Q('#ffc935',.4),Math.sin(a)*.38,.3,Math.cos(a)*.38);f.rotation.y=a+1.57}o.f=P3(o.m,cone,flat('#ffb52e'),0,-.1,0,[.2,.01,.2]);o.f.rotation.x=Math.PI},tap(o){if(o.t)return;o.t=.01;const k=nearK(o,1)[0];if(k)ride(o,k,0,99);[440,440,440,880].forEach((f,i)=>beep(f,.15,'square',.05,f,i*.45))},st(o,h){if(!o.t){o.f.scale.y=.01;return}o.t+=h;const t=o.t;let y=0;if(t>1.5&&t<3)y=Math.min(3.6,(t-1.5)**2*2.4);else if(t>=3)y=Math.max(0,3.6-(t-3)*1.6);o.m.position.y=.2+y;o.m.rotation.z=t<1.5?Math.sin(t*50)*.02:0;o.f.scale.y=t>1&&t<3?.7+Math.sin(t*60)*.2:t>=3&&y>0?.3:.01;if(t>1.5&&t<1.5+h)beep(120,1.2,'sawtooth',.08,600);if(t>=3)for(const k of kids)if(k.rd?.o===o){k.rd=null;k.u.set(rnd(-5,5),3,rnd(-2,3));k.w.set(9,9,9);bub(k,'Yeahhh!');if(!calm)party(50)}if(t>3&&y<=0)o.t=0},pos(o,i,v){return wpos(o,0,1.75+(o.m.position.y-.2)+KR,0,v)}},
{id:'duquay',n:'Đu quay khổng lồ',tr:3,p:55,d:'Chở được ba bé một lượt',b:[],mk(g,o){for(const z of[-.42,.42])for(const s of[-1,1]){const l=P3(g,cyl(.06,.06,2.5,10),Q('#fff7f2',.4),s*.42,1.15,z);l.rotation.z=s*.36}P3(g,RB(1.9,.12,1.3,.05),Q('#f2476a',.4),0,.06,0);o.m=new THREE.Group();o.m.position.y=2.25;g.add(o.m);for(const z of[-.32,.32])P3(o.m,new THREE.TorusGeometry(1.5,.05,10,60),Q(z>0?'#ffc935':'#5ec5e8',.35),0,0,z);for(let i=0;i<6;i++){const s=P3(o.m,box(3,.04,.04),Q('#fff'),0,0,i%2?.32:-.32);s.rotation.z=i*Math.PI/6*1}for(let i=0;i<24;i++){P3(o.m,bit,GLW(i%2?'#fff3b0':'#ff8a8f'),Math.cos(i/24*TAU)*1.5,Math.sin(i/24*TAU)*1.5,.39,[.045,.045,.03])}P3(o.m,bit,Q('#f2476a',.3),0,0,.4,[.2,.2,.1]);o.c=[...Array(6)].map((_,i)=>{const c=new THREE.Group();g.add(c);P3(c,cyl(.26,.2,.2,20),Q(['#ff7fa8','#ffc935','#8fd98a','#5ec5e8','#c79bff','#ff9a4a'][i],.4),0,-.4,0);for(const s of[-1,1])P3(c,cyl(.012,.012,.42,5),chrome,s*.22,-.2,0);return c});o.a=0;o.s=.3},tap(o){o.q=9;nearK(o,3).forEach((k,i)=>{if(!kids.some(x=>x.rd?.o===o&&x.rd.i===i*2))ride(o,k,i*2,9)});tune([659,784,880,1047])},st(o,h){o.q=Math.max(0,(o.q||0)-h);o.s=lerp(o.s,o.q?1.1:.3,h*2);o.a+=o.s*h;o.m.rotation.z=o.a;o.c.forEach((c,i)=>{const a=o.a+i*TAU/6;c.position.set(Math.cos(a)*1.5,2.25+Math.sin(a)*1.5,0)})},pos(o,i,v){const c=o.c[i].position;return wpos(o,c.x,c.y-.3+KR*.55,c.z,v)}},
/* giấy dán tường, sàn, phòng mới */
{id:'w1',n:'Tường Kẹo dâu',tr:1,p:6,sty:'w',v:1,d:'Giấy dán tường'},{id:'w2',n:'Tường Đêm sao',tr:2,p:12,sty:'w',v:2,d:'Giấy dán tường'},{id:'w3',n:'Tường Trời xanh',tr:1,p:8,sty:'w',v:3,d:'Giấy dán tường'},
{id:'l1',n:'Sàn Ca rô',tr:1,p:6,sty:'l',v:1,d:'Lót sàn'},{id:'l2',n:'Sàn Cỏ non',tr:1,p:8,sty:'l',v:2,d:'Lót sàn'},{id:'l3',n:'Sàn Mây bông',tr:2,p:12,sty:'l',v:3,d:'Lót sàn'},
{id:'r1',n:'Sân vườn',tr:1,p:15,rm:1,d:'Mở thêm phòng thứ hai'},{id:'r2',n:'Tầng thượng',tr:2,p:30,rm:2,d:'Mở thêm phòng thứ ba'}
];
ITEM.splice(ITEM.findIndex(i=>i.id==='w1'),0,
{id:'giuong',n:'Giường nhún',tr:1,p:8,at:[0],d:'Nhảy trên giường mà không bị la',b:[[-.8,.8,0,1.3,-1.15,-1.0]],mk(g,o){P3(g,RB(1.7,.35,2.2,.1),Q('#d99a5c',.6),0,.22,0);P3(g,RB(1.7,1.3,.14,.14),Q('#c98a55',.6),0,.68,-1.08);o.m=P3(g,RB(1.55,.3,2.05,.14),Q('#8fc9f5',.9),0,.5,.02);P3(g,RB(1.1,.2,.5,.1),Q('#fff',.9),0,.72,-.68)},st(o,h){o.q=Math.max(0,(o.q||0)-h*2.2);o.m.scale.y=1-Math.sin(o.q*9)*o.q*.4;for(const k of kids){loc(o,k.p,vC);if(k.rd||Math.abs(vC.x)>.85||Math.abs(vC.z)>1.1||vC.y>.66+KR||vC.y<.2)continue;k.p.y=.66+KR;if(k.u.y<-.6&&k!==held){k.u.y=Math.min(8.5,-k.u.y*.72+2.6);k.sv+=2;o.q=1;beep(200,.14,'sine',.09,420)}else if(k.u.y<0)k.u.y=0;k.u.x*=.99;k.u.z*=.99}}},
{id:'trong',n:'Dàn trống',tr:2,p:15,at:[0],d:'Chạm là đánh một đoạn, bé rớt trúng cũng kêu',b:[[-.42,.42,0,.86,-.3,.3]],mk(g,o){const b=P3(g,cyl(.44,.44,.55,32),Q('#f2476a',.3),0,.46,0);b.rotation.x=1.57;const f=P3(g,cyl(.4,.4,.57,32),Q('#fffaf0',.6),0,.46,0);f.rotation.x=1.57;o.m=[[-.42,.98,.2,.24,'#ffc52e'],[.42,.98,.2,.24,'#4fb8ec'],[-.85,.62,.35,.3,'#8fd98a']].map(([x,y,z,r,c])=>{const t=new THREE.Group();t.position.set(x,y,z);g.add(t);P3(t,cyl(r,r,.24,24),Q(c,.35),0,0,0);P3(t,cyl(r*.93,r*.93,.26,24),Q('#fffaf0',.6),0,0,0);return t});for(const s of[-1,1]){P3(g,cyl(.02,.02,1.4,6),chrome,s*.95,.7,-.2);const c=P3(g,cyl(.36,.36,.03,28),Q('#ffcf45',.2,{metalness:.6}),s*.95,1.42,-.2);c.rotation.z=s*.15;o.m.push(c)}},bt(o,i){o.k=o.k||[];o.k[i]=1;const f=[[180,'sine',90],[240,'sine',120],[130,'sine',60],[5200,'square',3000],[6200,'square',4000]][i];beep(f[0],i>2?.12:.16,f[1],i>2?.02:.2,f[2])},tap(o){o.s=[0,3,1,3,0,0,1,4,2,2,1,1,0,3,4];o.t=0},hit(o){this.bt(o,Math.random()*3|0)},st(o,h){if(o.s?.length){o.t-=h;if(o.t<=0){o.t=.16;this.bt(o,o.s.shift())}}o.m.forEach((m,i)=>{const k=o.k?.[i]||0;if(o.k)o.k[i]=Math.max(0,k-h*5);m.scale.setScalar(1+k*.12)})}},
{id:'bontam',n:'Bồn tắm bong bóng',tr:2,p:16,at:[0],d:'Thả bé vô tắm, bong bóng bay đầy phòng',b:[],mk(g,o){const t=P3(g,new THREE.TorusGeometry(.95,.2,14,44),Q('#fff',.2),0,.5,0,[1,.72,1.3]);t.rotation.x=1.57;P3(g,cyl(.98,.75,.5,40),Q('#ff9ec2',.25),0,.27,0,[1,1,.72]);const w=P3(g,cyl(.88,.88,.05,40),std('#a9e6ff',.1),0,.46,0,[1,1,.72]);w.castShadow=false;for(let i=0;i<12;i++){const a=i*2.4,q=.25+(i%3)*.22;P3(g,bit,Q('#fff',.3),Math.sin(a)*q,.53,Math.cos(a)*q*.7,[.16,.11,.15])}P3(g,cyl(.04,.04,.6),chrome,-.98,.85,0);const f=P3(g,cyl(.04,.04,.3),chrome,-.85,1.13,0);f.rotation.z=1.57;o.m=[...Array(9)].map(()=>{const b=P3(g,bit,std('#d6f3ff',.02,{transparent:true,opacity:.42,envMapIntensity:2,depthWrite:false}),0,-5,0);b.castShadow=false;return b});o.p=o.m.map((_,i)=>[rnd(-.6,.6),rnd(.5,3.6),rnd(-.4,.4),rnd(.07,.17)])},tap(o){o.q=4;beep(900,.3,'sine',.06,1600)},st(o,h){let inn=0;for(const k of kids){loc(o,k.p,vC);if(k.rd||k===held||Math.hypot(vC.x,vC.z*1.35)>.9||vC.y>1.3)continue;inn=1;k.u.multiplyScalar(1-2.5*h);if(k.p.y<.78+Math.sin(clock*3+k.p.x*4)*.04)k.u.y+=26*h}o.q=Math.max(inn?.6:0,(o.q||0)-h);o.p.forEach((p,i)=>{p[1]+=h*(.55+i*.04);if(p[1]>3.8){if(o.q>0)p[1]=.55;else p[1]=99}else if(p[1]>50&&o.q>0&&Math.random()<h*2)p[1]=.55;o.m[i].position.set(p[0]+Math.sin(clock*1.6+i)*.16,p[1]>50?-9:p[1],p[2]);o.m[i].scale.setScalar(p[3])})}},
{id:'hoa',n:'Luống hoa',tr:1,p:5,at:[1],d:'Chạm để tưới, tưới ba lần là nở',b:[[-.9,.9,0,.24,-.4,.4]],mk(g,o){P3(g,RB(1.9,.28,.9,.08),Q('#c98a55',.7),0,.14,0);P3(g,box(1.72,.06,.72),Q('#6b4326',.95),0,.27,0);o.m=[];for(let i=0;i<8;i++){const f=new THREE.Group();f.position.set(-.72+(i%4)*.48,.28,i<4?-.18:.18);g.add(f);P3(f,cyl(.02,.025,.42,6),Q('#4fae57',.7),0,.21,0);P3(f,bit,Q('#6cc56a',.7),.09,.16,0,[.1,.035,.05]).rotation.z=.5;const h=new THREE.Group();h.position.y=.44;f.add(h);const c=['#ff7fa8','#ffd54a','#c79bff','#ff8a5a'][i%4];for(let k=0;k<6;k++)P3(h,bit,Q(c,.6),Math.sin(k*1.047)*.1,Math.cos(k*1.047)*.1,.02,[.08,.08,.035]);P3(h,bit,Q(i%4===1?'#ff9a2e':'#ffe27a',.6),0,0,.05,[.06,.06,.04]);o.m.push([f,h])}o.w=1;o.v=1},tap(o){o.w=o.w>=3?1:o.w+1;beep(1200,.25,'sine',.05,700);if(o.w===3){tune([784,988,1175]);$('rm').textContent='Hoa nở rồi, xinh quá!'}else $('rm').textContent='Tưới thêm nữa đi, hoa sắp nở!'},st(o,h){o.v=lerp(o.v,o.w,h*3);o.m.forEach(([f,q],i)=>{f.scale.setScalar(.45+o.v*.2);q.scale.setScalar(.35+Math.max(0,o.v-1)*.6);f.rotation.z=Math.sin(clock*1.6+i)*.07})}},
{id:'benh',n:'Bập bênh',tr:1,p:9,at:[1],d:'Chạm là hai bé leo lên nhún',b:[[-.18,.18,0,.4,-.25,.25]],mk(g,o){P3(g,cone,Q('#5ec5e8',.5),0,.26,0,[.34,.55,.34]);o.m=new THREE.Group();o.m.position.y=.52;g.add(o.m);P3(o.m,RB(3,.1,.42,.04),Q('#ffc52e',.45),0,0,0);for(const s of[-1,1]){P3(o.m,RB(.5,.07,.5,.05),Q('#f2476a',.5),s*1.2,.08,0);const h=P3(o.m,cyl(.03,.03,.34,8),chrome,s*.86,.2,0)}},tap(o){o.q=8;nearK(o,2).forEach((k,i)=>{if(!kids.some(x=>x.rd?.o===o&&x.rd.i===i))ride(o,k,i,8)});beep(440,.2,'sine',.08,660)},st(o,h){o.q=Math.max(0,(o.q||0)-h);o.p=(o.p||0)+h*(o.q?3.4:0);o.a=lerp(o.a||0,o.q?Math.sin(o.p)*.27:.2,h*6);o.m.rotation.z=o.a;if(o.q&&Math.sign(Math.cos(o.p))!==o.c){o.c=Math.sign(Math.cos(o.p));beep(o.c>0?520:390,.12,'sine',.05)}},pos(o,i,v){const s=i?1:-1;return wpos(o,s*1.2*Math.cos(o.a),.6+s*1.2*Math.sin(o.a)+KR,0,v)}},
{id:'hoboi',n:'Hồ bơi phao',tr:2,p:17,at:[1,2],d:'Thả bé vô là nổi lềnh bềnh',mk(g,o){[['#ff7fa8',.18],['#fff',.44],['#5ec5e8',.7]].forEach(([c,y])=>{const t=P3(g,new THREE.TorusGeometry(1.2,.17,14,52),Q(c,.25),0,y,0);t.rotation.x=1.57});o.m=P3(g,cyl(1.15,1.15,.05,48),std('#62c9f5',.05,{envMapIntensity:1.3,transparent:true,opacity:.88}),0,.58,0);o.m.castShadow=false;o.w=[0,1,2].map(()=>{const r=P3(g,new THREE.RingGeometry(.9,1,36),flat('#fff',{transparent:true,opacity:0,depthWrite:false}),0,.615,0);r.rotation.x=-1.57;r.castShadow=false;return r});o.r_=[0,0,0]},st(o,h){for(const k of kids){const dx=k.p.x-o.x,dz=k.p.z-o.z,q=Math.hypot(dx,dz);if(k.rd||k===held||q>1.45||k.p.y>1.35){k.wt=0;continue}if(q<1.02){if(!k.wt&&k.u.y<-1){const i=o.r_.indexOf(Math.min(...o.r_));o.r_[i]=1;o.w[i].position.set(0,.615,0);beep(500,.25,'sine',.12,140);bub(k,'Tùm!')}k.wt=1;k.u.x*=1-1.6*h;k.u.z*=1-1.6*h;const lv=.86+Math.sin(clock*2+k.p.x*3)*.05;k.u.y+=((lv-k.p.y)*42-k.u.y*5+(moon?2.6:15))*h;k.u.x+=Math.sin(clock*.7+k.p.z*2)*.5*h;if(q>.68){k.u.x-=dx*3*h;k.u.z-=dz*3*h}}else if(k.p.y<.82+KR*.6){k.p.y=.82+KR*.6;if(k.u.y<0)k.u.y*=-.3;k.u.x-=dx*2*h*6;k.u.z-=dz*2*h*6}}o.w.forEach((r,i)=>{o.r_[i]=Math.max(0,o.r_[i]-h*.9);r.scale.setScalar(.2+(1-o.r_[i])*.9);r.material.opacity=o.r_[i]*.8})}},
{id:'phun',n:'Vòi phun nước',tr:2,p:14,at:[1],d:'Chạm để bật tắt, bé đi ngang bị xịt',b:[[-.16,.16,0,.4,-.16,.16]],mk(g,o){P3(g,cyl(.55,.65,.14,32),Q('#c9d3e0',.4),0,.07,0);P3(g,cyl(.1,.16,.4,16),Q('#5ec5e8',.3),0,.3,0);o.m=new THREE.InstancedMesh(bit,std('#a9e6ff',.05,{transparent:true,opacity:.8}),48);o.m.frustumCulled=false;g.add(o.m);o.on=true},tap(o){o.on=!o.on;beep(o.on?300:700,.3,'sine',.06,o.on?900:300)},st(o,h){o.s=lerp(o.s||0,o.on?1:0,h*3);for(let i=0;i<48;i++){const a=(i%8)/8*TAU+clock*.6,t=((clock*.9+(i>>3)/6)%1)*1.0,v=1.15*o.s;m4.makeScale(.055,.055,.055).setPosition(Math.cos(a)*t*v,o.s<.05?-3:.5+t*3.0*o.s-t*t*3.4,Math.sin(a)*t*v);o.m.setMatrixAt(i,m4)}o.m.instanceMatrix.needsUpdate=true;if(o.on)for(const k of kids){const dx=k.p.x-o.x,dz=k.p.z-o.z,q=Math.hypot(dx,dz);if(k.rd||k===held||q>1.1||k.p.y>1.6)continue;k.u.y+=20*(1-k.p.y/1.8)*h;k.u.x+=dx/(q||1)*7*h;k.u.z+=dz/(q||1)*7*h;if(Math.random()<h*1.2)bub(k,'Ướt nhẹp!')}}},
{id:'kinh',n:'Kính thiên văn',tr:2,p:14,at:[2],d:'Chạm để ngắm mưa sao băng',b:[[-.3,.3,0,1.2,-.3,.3]],mk(g,o){for(let i=0;i<3;i++){const a=i*TAU/3,l=P3(g,cyl(.03,.04,1.2,8),Q('#c98a55',.6),Math.sin(a)*.24,.56,Math.cos(a)*.24);l.rotation.set(-Math.cos(a)*.38,0,Math.sin(a)*.38)}o.m=new THREE.Group();o.m.position.y=1.2;o.m.rotation.x=-.65;g.add(o.m);const t=P3(o.m,cyl(.2,.16,1.1,24),Q('#4a5bb5',.3),0,0,-.1);t.rotation.x=-1.57;const e=P3(o.m,cyl(.22,.22,.1,24),Q('#ffcf45',.25),0,0,-.64);e.rotation.x=1.57;const y=P3(o.m,cyl(.09,.09,.25,16),Q('#ffcf45',.25),0,0,.55);y.rotation.x=1.57;o.s=[...Array(7)].map(()=>{const s=put(RB(.9,.035,.035,.015,.01),flat('#fff6c4',{transparent:true,opacity:0}),0,0,0,g,0);s.rotation.z=.5;return s});o.c=o.s.map(()=>-1)},tap(o){o.q=5;const k=nearK(o,1)[0];if(k)bub(k,'Ước gì trúng mắt cầu vồng!');tune([1319,1568,2093])},st(o,h){o.q=Math.max(0,(o.q||0)-h);o.c.forEach((c,i)=>{if(c<0&&o.q&&Math.random()<h*1.6){o.c[i]=0;const a=-o.r*Math.PI/2,x=rnd(-2,3.4)-o.x,z=-RZ+.15-o.z;o.s[i].userData.p=[x,rnd(3.4,5.6),z,a]}if(o.c[i]>=0){o.c[i]+=h*1.5;const[x,y,z,a]=o.s[i].userData.p,t=o.c[i],X=x-t*2.2,Y=y-t*1.25,cs=Math.cos(a),sn=Math.sin(a);o.s[i].position.set(X*cs+z*sn,Y,-X*sn+z*cs);o.s[i].rotation.y=a;o.s[i].material.opacity=Math.sin(Math.min(1,t)*Math.PI);if(t>=1){o.c[i]=-1;o.s[i].material.opacity=0}}})}},
{id:'phaohoa',n:'Dàn pháo hoa',tr:3,p:42,at:[1,2],d:'Chạm để bắn cả tràng',b:[[-.6,.6,0,.45,-.35,.35]],mk(g,o){P3(g,RB(1.3,.22,.8,.06),Q('#33264f',.5),0,.11,0);['#f2476a','#ffc52e','#4fb8ec','#8fd98a','#c79bff'].forEach((c,i)=>{const t=P3(g,cyl(.1,.1,.6,18),Q(c,.4),-.48+i*.24,.45,0);t.rotation.z=(2-i)*.12});o.m=new THREE.InstancedMesh(bit,flat('#fff'),180);o.m.frustumCulled=false;o.m.count=0;g.add(o.m);o.p=[];o.l=[]},tap(o){if(o.l.length)return;for(let i=0;i<7;i++)o.l.push({t:-i*.55,x:rnd(-1.9,1.9)-o.x*.6,y:rnd(3.4,5.4),c:Math.random(),d:0});night=true;o.nt=6.5},st(o,h){if(o.nt>0){o.nt-=h;if(o.nt<=0)night=false}for(const r of o.l){r.t+=h;if(r.t>0&&!r.s){r.s=1;beep(300,.5,'sine',.05,1400)}if(r.t>.6&&!r.d){r.d=1;beep(110,.35,'sawtooth',.09,40);const cc=new THREE.Color();for(let i=0;i<24;i++){const u=Math.random()*2-1,a=rnd(0,TAU),q=Math.sqrt(1-u*u),v=rnd(1.6,2.2);o.p.push({x:r.x,y:r.y,z:-.4,vx:Math.cos(a)*q*v,vy:u*v,vz:Math.sin(a)*q*v*.5,t:1.15,c:cc.setHSL((r.c+(i%2)*.12)%1,.95,.65).clone()})}for(const k of kids)if(!k.rd&&Math.random()<.5)k.u.y=Math.max(k.u.y,rnd(1.5,3))}}o.l=o.l.filter(r=>r.t<.62);let n=0;for(const r of o.l)if(r.t>0){m4.makeScale(.06,.12,.06).setPosition(r.x*r.t/.6,.6+(r.y-.6)*Math.sin(r.t/.6*1.57),-.4*r.t/.6);o.m.setMatrixAt(n,m4);o.m.setColorAt(n++,Ca)}for(const p of o.p){p.t-=h;p.vy-=2*h;p.vx*=1-1.1*h;p.vy*=1-1.1*h;p.vz*=1-1.1*h;p.x+=p.vx*h;p.y+=p.vy*h;p.z+=p.vz*h;if(p.t>0&&n<180){const s=.075*Math.min(1,p.t*1.6);m4.makeScale(s,s,s).setPosition(p.x,p.y,p.z);o.m.setMatrixAt(n,m4);o.m.setColorAt(n++,p.c)}}o.p=o.p.filter(p=>p.t>0);o.m.count=n;o.m.instanceMatrix.needsUpdate=true;if(o.m.instanceColor)o.m.instanceColor.needsUpdate=true}},
{id:'khinh',n:'Khinh khí cầu',tr:3,p:50,at:[1,2],d:'Chở hai bé bay lên ngắm cảnh',b:[],mk(g,o){o.m=new THREE.Group();g.add(o.m);const c=['#ff6b8a','#fff','#ffc52e','#fff','#5ec5e8','#fff','#ff6b8a','#fff','#ffc52e','#fff','#5ec5e8','#fff'];c.forEach((k,i)=>{P3(o.m,new THREE.SphereGeometry(1.0,6,20,i/12*TAU,TAU/12),Q(k,.45,{side:2}),0,2.75,0,[1,1.12,1])});P3(o.m,cyl(.42,.3,.3,24),Q('#f2476a',.5),0,1.68,0);for(const x of[-.38,.38])for(const z of[-.26,.26])P3(o.m,cyl(.015,.015,.95,5),Q('#8a5a38',.7),x,1.2,z);P3(o.m,RB(1.35,.42,.85,.12),Q('#c98a55',.8),0,.3,0);P3(o.m,RB(1.42,.1,.92,.05),Q('#a86c3c',.7),0,.52,0);o.y=0},tap(o){if(o.q>0)return;o.q=11;nearK(o,2).forEach((k,i)=>ride(o,k,i,10.6));tune([523,659,784,1047],.18)},st(o,h){o.q=Math.max(0,(o.q||0)-h);const w=o.q>2.2?1.7:0;o.y+=(w-o.y)*h*.9;o.m.position.set(Math.sin(clock*.7)*.25*o.y,o.y+Math.sin(clock*1.4)*.05,0);o.m.rotation.z=Math.sin(clock*.9)*.04*o.y},pos(o,i,v){const p=o.m.position;return wpos(o,p.x+(i?.34:-.34),p.y+.62+KR*.55,.05,v)}});
const Ca=new THREE.Color('#fff3b0');for(const[i,a]of[['tenlua',[1,2]],['duquay',[1,2]],['leu',[1,2]],['beca',[0,2]],['tivi',[0,2]]])ITEM.find(x=>x.id===i).at=a;
const RIN=['Phòng khách','Sân vườn','Tầng thượng'],where=it=>it.at?it.at.map(i=>RIN[i]).join(', '):'';
const IT=Object.fromEntries(ITEM.map(i=>[i.id,i])),RNAME=RIN,MAXF=12;
const homeDef=()=>({r:0,open:[1,0,0],inv:{},wl:[0],fl:[0],rooms:[{f:[['sofa',-2.05,-1.75,0],['bat',2.15,1.2,0]],w:0,l:0},{f:[],w:3,l:2},{f:[],w:2,l:3}]});
function cleanHome(h){const d=homeDef();if(!h||typeof h!=='object')return d;const o=[1,h.open?.[1]?1:0,h.open?.[2]?1:0],li=(a,z)=>[...new Set([0,...(Array.isArray(a)?a:[]).map(x=>num(x,3))])],f=x=>clamp(+x||0,-4,6);
  return{open:o,r:o[num(h.r,2)]?num(h.r,2):0,inv:cnts(h.inv,n=>IT[n]?.mk),wl:li(h.wl),fl:li(h.fl),rooms:[0,1,2].map(i=>{const q=h.rooms?.[i];return q?{f:(Array.isArray(q.f)?q.f:[]).filter(x=>Array.isArray(x)&&IT[x[0]]?.mk).slice(0,MAXF).map(x=>[x[0],f(x[1]),f(x[2]),num(x[3],3)]),w:num(q.w,3),l:num(q.l,3)}:d.rooms[i]})}}
/* ================= Phòng chơi và xây nhà ================= */
const room=new THREE.Scene();room.environment=scene.environment;const hemi=new THREE.HemisphereLight('#fff','#ffd9b8',.55);room.add(hemi);
const ql=new THREE.DirectionalLight('#fff1dc',.95);ql.position.set(4,9,8);ql.castShadow=true;ql.shadow.mapSize.set(1024,1024);Object.assign(ql.shadow.camera,{left:-5.5,right:5.5,top:6.5,bottom:-5,near:2,far:26});ql.shadow.bias=-.0006;ql.shadow.normalBias=.02;room.add(ql);
const lampL=new THREE.PointLight('#ffc36b',0,9,1.6);room.add(lampL);
const RX=3.3,RZ=2.4,ZF=3.2,RY=6.2;
const rep=(t,x,y)=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(x,y);return t},dots=(a,b)=>rep(tex(256,256,(c,w)=>{c.fillStyle=a;c.fillRect(0,0,w,w);c.fillStyle=b;for(const[x,y]of[[64,64],[192,192]]){c.beginPath();c.arc(x,y,22,0,TAU);c.fill()}}),9,6);
const WT_=[()=>dots('#7cc6b8','#8ad0c3'),()=>rep(tex(256,256,(c,w)=>{c.fillStyle='#ffb9cb';c.fillRect(0,0,w,w);c.fillStyle='#ffc9d7';c.fillRect(0,0,64,w);c.fillRect(128,0,64,w);for(const[x,y]of[[96,70],[224,190]]){c.fillStyle='#f2476a';c.beginPath();c.moveTo(x-17,y-8);c.quadraticCurveTo(x,y-22,x+17,y-8);c.quadraticCurveTo(x+14,y+14,x,y+24);c.quadraticCurveTo(x-14,y+14,x-17,y-8);c.fill();c.fillStyle='#5fb85a';c.beginPath();c.ellipse(x,y-13,12,5,0,0,TAU);c.fill()}}),8,5),
 ()=>rep(tex(256,256,(c,w)=>{c.fillStyle='#2f3474';c.fillRect(0,0,w,w);for(let i=0;i<22;i++){const x=(i*71+20)%240+8,y=(i*113+30)%240+8,r=i%5?3:9;c.fillStyle=i%3?'#fff3b0':'#a9c8ff';c.beginPath();for(let k=0;k<8;k++){const q=k%2?r*.4:r,a=k/8*TAU;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.fill()}}),6,3.6),
 ()=>rep(tex(1024,560,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#69bdf0');g.addColorStop(1,'#d5f1ff');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#fff';for(const[x,y,s]of[[180,190,1],[520,120,1.2],[840,220,.9]])for(const[a,b,r]of[[0,0,34],[-36,8,24],[36,8,26]]){c.beginPath();c.arc(x+a*s,y+b*s,r*s,0,TAU);c.fill()}for(const[x,r,k]of[[120,190,'#8fd08a'],[480,230,'#7cc678'],[900,210,'#8fd08a']]){c.fillStyle=k;c.beginPath();c.arc(x,h+r*.42,r,0,TAU);c.fill()}}),2,1)];
const FT_=[()=>rep(tex(256,256,(c,w)=>{for(let i=0;i<4;i++){c.fillStyle=['#c98a55','#d1935e','#c4844f','#cc8e5a'][i];c.fillRect(0,i*64,w,63);c.fillStyle='#a86c3c';c.fillRect(0,i*64+62,w,2);c.fillRect((i*97)%w,i*64,2,63)}}),6,18),()=>rep(tex(256,256,(c,w)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.fillStyle=(i+j)%2?'#fff3e2':'#ff9db3';c.fillRect(i*64,j*64,64,64)}}),6,14),
 ()=>rep(tex(256,256,(c,w)=>{c.fillStyle='#86c95f';c.fillRect(0,0,w,w);for(let i=0;i<90;i++){c.fillStyle=i%2?'#79bd54':'#96d56d';c.beginPath();c.ellipse((i*67)%w,(i*151)%w,3,11,(i%5-2)*.2,0,TAU);c.fill()}for(let i=0;i<5;i++){c.fillStyle='#fff';c.beginPath();c.arc((i*103+30)%w,(i*77+40)%w,6,0,TAU);c.fill();c.fillStyle='#ffd23b';c.beginPath();c.arc((i*103+30)%w,(i*77+40)%w,3,0,TAU);c.fill()}}),6,14),
 ()=>rep(tex(256,256,(c,w)=>{c.fillStyle='#cfc5f5';c.fillRect(0,0,w,w);c.fillStyle='#e2dbfb';for(const[x,y]of[[60,70],[190,190],[200,40],[50,200]])for(const[a,r]of[[0,28],[-26,18],[26,20]]){c.beginPath();c.arc(x+a,y,r,0,TAU);c.fill()}}),6,14)];
const wT=[],fT=[],wMat=std('#f6f6f6',.95,{envMapIntensity:.45}),fMat=std('#fff',.8,{envMapIntensity:.4}),winG=new THREE.Group();room.add(winG);
put(new THREE.PlaneGeometry(26,14),wMat,0,6,-RZ-.05,room);put(new THREE.PlaneGeometry(26,60),fMat,0,0,24,room).rotation.x=-Math.PI/2;put(box(26,.35,.12),std('#fff7ea',.5),0,.17,-RZ,room);
put(RB(2.1,2.3,.12,.12),std('#fff7ea',.5),-1.9,3.9,-RZ+.02,winG);
put(new THREE.PlaneGeometry(1.8,2),flat('#fff',{map:tex(256,280,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#6cc3f2');g.addColorStop(1,'#d9f3ff');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#fff';for(const[x,y]of[[70,90],[180,150]])for(const[a,r]of[[0,24],[-24,16],[24,18]]){c.beginPath();c.arc(x+a,y,r,0,TAU);c.fill()}c.fillStyle='#74bd63';c.beginPath();c.ellipse(120,h+20,190,70,0,0,TAU);c.fill();c.fillStyle='#fff7ea';c.fillRect(w/2-5,0,10,h);c.fillRect(0,h/2-5,w,10)})}),-1.9,3.9,-RZ+.1,winG,0);
put(RB(1.9,1.35,.1,.1),std('#fff7ea',.5),1.7,4.05,-RZ+.08,room);put(new THREE.TorusGeometry(.36,.03,8,4),std('#f2476a',.5),1.7,3.9,-RZ+.16,room,0).rotation.z=Math.PI/4;
const HP=[1.7,3.35,-1.42],HR=.8;{const h=put(new THREE.TorusGeometry(HR,.055,12,48),std('#ff6a2b',.35),...HP,room);h.rotation.x=Math.PI/2;put(box(.3,.08,.3),std('#ff6a2b',.35),HP[0],HP[1],-2.25,room);put(new THREE.CylinderGeometry(HR*.98,HR*.68,.85,16,3,true),flat('#fff',{transparent:true,opacity:.75,wireframe:true}),HP[0],HP[1]-.45,HP[2],room,0)}
const RIM=[...Array(16)].map((_,i)=>[HP[0]+Math.cos(i/16*TAU)*HR,HP[1],HP[2]+Math.sin(i/16*TAU)*HR]),BB=[.75,2.65,3.38,4.72,-2.4,-2.27];
let kids=[],held=null,rmode=0,moon=false,fc=null,racc=0,furn=[],SB=[BB],pickF=null,dragF=null;const KR=.5,vA=new V3(),vB=new V3(),vC=new V3(),UP=new V3(0,1,0),qA=new THREE.Quaternion(),nn=new V3();
const TALK=['Hihi','Nữa đi!','Ui da','Bay nè!','Chóng mặt quá','Ôm cái coi','Yeah!','Nhột nha','Á á á','Thích ghê','Chơi với tui đi','Nhà đẹp quá'];
/* dựng đồ theo dữ liệu đã lưu */
const cur=()=>S.home.rooms[S.home.r];
function spawnF(a){const it=IT[a[0]],g=new THREE.Group(),o={it,dat:a,g,x:a[1],z:it.wall?0:a[2],y:it.wall?a[2]:0,r:a[3]};it.mk(g,o);g.traverse(m=>{m.userData.o=o});room.add(g);place(o);return o}
function place(o){const{it,dat:a}=o;if(it.wall){a[1]=o.x=clamp(rnd8(o.x*8,0)/8,-RX+.4,RX-.4);a[2]=o.y=clamp(rnd8(o.y*8,0)/8,1.7,5.4);o.g.position.set(o.x,o.y,-RZ+.06)}
  else{a[1]=o.x=clamp(rnd8(o.x*4,0)/4,-RX+.55,RX-.55);a[2]=o.z=clamp(rnd8(o.z*4,0)/4,-RZ+.65,ZF-.6);a[3]=o.r;o.g.position.set(o.x,0,o.z);o.g.rotation.y=o.r*Math.PI/2}}
function colF(){SB=[BB];for(const o of furn)for(const b of o.it.b||[]){let[x0,x1,y0,y1,z0,z1]=b;for(let i=0;i<o.r;i++)[x0,x1,z0,z1]=[z0,z1,-x1,-x0];const c=[o.x+x0,o.x+x1,y0,y1,o.z+z0,o.z+z1];c.o=o;SB.push(c)}}
function buildRoom(){stopAct(1);dance=0;for(const k of kids)k.rd=null;for(const o of furn)room.remove(o.g);night=false;party_=0;pickF=null;const q=cur();furn=q.f.map(spawnF);colF();
  wMat.map=wT[q.w]||(wT[q.w]=WT_[q.w]());fMat.map=fT[q.l]||(fT[q.l]=FT_[q.l]());wMat.needsUpdate=fMat.needsUpdate=true;winG.visible=S.home.r===0;document.querySelectorAll('#rr_ button').forEach((b,i)=>{b.setAttribute('aria-pressed',i===S.home.r);b.textContent=RNAME[i]+(S.home.open[i]?'':' (khoá)')})}
function roomSync(){S.room=S.room.filter(([n,v])=>S.eb[n]?.[v]);const want=new Set(S.room.map(([n,v])=>n+v));kids=kids.filter(k=>want.has(k.key)||(room.remove(k.m),false));
  for(const[n,v]of S.room)if(!kids.some(k=>k.key===n+v)){const t=BY[n],m=figure(t,v);if(luxE(v))m.add(sparks());m.scale.setScalar(KR);room.add(m);kids.push({key:n+v,t,v,m,p:new V3(rnd(-1.4,1.2),rnd(2.5,5),rnd(0,2.2)),u:new V3(),w:new V3(rnd(-2,2),rnd(-2,2),rnd(-2,2)),s:0,sv:0,py:9})}}
function bump(k,n,pen,e){k.p.addScaledVector(n,pen);const vn=k.u.dot(n);
  if(vn<0){k.u.addScaledVector(n,-(1+(vn<-1?e:0))*vn);if(vn<-2){k.sv+=Math.min(3.5,-vn*.45);if(vn<-4)beep(150+Math.random()*80,.07,'sine',Math.min(.12,-vn*.012),90)}
    vA.copy(n).multiplyScalar(-KR);vB.copy(k.w).cross(vA).add(k.u);vB.addScaledVector(n,-vB.dot(n)).multiplyScalar(-.28*Math.min(1,.3-vn));k.u.add(vB);k.w.add(vC.copy(vA).cross(vB).multiplyScalar(1/(.4*KR*KR)))}}
const n2=new V3();
function roomStep(h){const g=moon?2.6:15;
  for(const o of furn)o.it.st?.(o,h);actStep(h);
  for(const k of kids){k.py=k.p.y;
    if(k.rd){const r=k.rd;if((r.t-=h)<0||!furn.includes(r.o)){k.rd=null;k.u.set(rnd(-1.5,1.5),5,rnd(1,2.5));k.sv+=2}else{r.o.it.pos(r.o,r.i,vA);k.p.lerp(vA,Math.min(1,h*14));if(k.p.distanceTo(vA)<.12)k.p.copy(vA);k.u.set(0,0,0);k.w.multiplyScalar(.9);k.m.quaternion.slerp(qA.identity(),h*6)}k.sv+=(-k.s*220-k.sv*11)*h;k.s=clamp(k.s+k.sv*h,-.25,.3);continue}
    if(k===held){vA.copy(k.to).sub(k.p);k.u.lerp(vA.multiplyScalar(14),.35);if(k.u.length()>16)k.u.setLength(16)}else k.u.y-=g*h;
    k.u.multiplyScalar(1-.12*h);k.p.addScaledVector(k.u,h);
    vA.set(0,1,0).applyQuaternion(k.m.quaternion);k.w.addScaledVector(vB.copy(vA).cross(UP),(k===held?30:13)*h);vA.set(0,0,1).applyQuaternion(k.m.quaternion);k.w.y+=(-vA.x)*(k.u.lengthSq()<.5?2.2:0)*h;k.w.multiplyScalar(1-1.1*h);
    const a=k.w.length();if(a>18)k.w.setLength(18);if(a>.001)k.m.quaternion.premultiply(qA.setFromAxisAngle(vB.copy(k.w).normalize(),Math.min(a,18)*h)).normalize();
    k.sv+=(-k.s*220-k.sv*11)*h;k.s=clamp(k.s+k.sv*h,-.25,.3);
    for(const[c,s,l]of[['x',1,-RX],['x',-1,RX],['z',1,-RZ],['z',-1,ZF],['y',1,0],['y',-1,RY]]){const d=s>0?k.p[c]-l:l-k.p[c];if(d<KR)bump(k,n2.set(0,0,0).setComponent('xyz'.indexOf(c),s),KR-d,.62)}
    if(!k.rc)for(const b of SB){n2.set(k.p.x-clamp(k.p.x,b[0],b[1]),k.p.y-clamp(k.p.y,b[2],b[3]),k.p.z-clamp(k.p.z,b[4],b[5]));const d=n2.length();if(d>=KR)continue;const v=k.u.y;if(d<.0001){k.p.y=b[3]+KR;k.u.y=Math.max(1,k.u.y);continue}bump(k,n2.divideScalar(d),KR-d,.45);if(b.o?.it.hit&&v<-1.5)b.o.it.hit(b.o,k)}
    for(const q of RIM){n2.set(k.p.x-q[0],k.p.y-q[1],k.p.z-q[2]);const d=n2.length();if(d<KR+.05&&d>.0001)bump(k,n2.divideScalar(d),KR+.05-d,.5)}
    if(k.py>HP[1]&&k.p.y<=HP[1]&&k!==held&&Math.hypot(k.p.x-HP[0],k.p.z-HP[2])<HR*.7)dunk(k)}
  for(let i=0;i<kids.length;i++)for(let j=i+1;j<kids.length;j++){const a=kids[i],b=kids[j];if(a.rd&&b.rd||a.rc&&b.rc)continue;n2.copy(b.p).sub(a.p);const d=n2.length();if(d>=KR*2||d<.0001)continue;n2.divideScalar(d);const wa=a.rd?0:b.rd?1:.5,o=KR*2-d,v=vA.copy(b.u).sub(a.u).dot(n2);a.p.addScaledVector(n2,-o*wa);b.p.addScaledVector(n2,o*(1-wa));if(v<0){const J=-v*(v<-1?1.7:1);a.u.addScaledVector(n2,-J*wa);b.u.addScaledVector(n2,J*(1-wa));if(v<-2){a.sv+=1.5;b.sv+=1.5}}}
}
function dunk(k){const d=new Date(),day=d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate();if(S.hd!==day){S.hd=day;S.hc=0}let x='';if(S.hc<10){S.hc++;S.xu++;x=` +1 xu (hôm nay ${S.hc}/10)`;save();ui()}$('rm').textContent=`${k.t.n} vào rổ!${x}`;bub(k,'Vào rổ!');tune([659,784,1047]);if(!calm){party(50);for(const b of bits){b.x=HP[0]+rnd(-.5,.5);b.y=HP[1];b.z=HP[2]+.5}}}
let bubK=null,bubT=0;function bub(k,t){bubK=k;bubT=1.3;$('bb').textContent=t;$('bb').style.opacity=1}
/* chạm, kéo, chọi */
const ndc=e=>new THREE.Vector2(e.clientX/W*2-1,1-e.clientY/H*2);
const near=e=>{rc.setFromCamera(ndc(e),camera);let b=null,bd=1e9;for(const k of kids){const d=rc.ray.distanceToPoint(k.p);if(d<KR*1.2){const z=k.p.distanceTo(camera.position);if(z<bd){bd=z;b=k}}}return b},pl=new THREE.Plane(),nearF=e=>{rc.setFromCamera(ndc(e),camera);return rc.intersectObjects(furn.map(o=>o.g),true)[0]?.object.userData.o};
let tr=[],moved=0,lx=0,ly=0,tapF=null;
function grabTo(e){rc.setFromCamera(ndc(e),camera);if(rc.ray.intersectPlane(pl,vC))held.to.set(clamp(vC.x,-RX+KR,RX-KR),clamp(vC.y,KR,RY-KR),held.to.z)}
function roomDown(e){moved=0;lx=e.clientX;ly=e.clientY;tapF=null;if(fc)return;if(act&&actDown(e))return;
  if(rmode===2){const o=nearF(e);pickF=o||null;dragF=o||null;if(o){if(o.it.wall)pl.setFromNormalAndCoplanarPoint(vA.set(0,0,1),vB.set(0,0,-RZ));else pl.setFromNormalAndCoplanarPoint(UP,vB.set(0,0,0));rc.setFromCamera(ndc(e),camera);if(rc.ray.intersectPlane(pl,vC))dragF.off=[o.x-vC.x,(o.it.wall?o.y-vC.y:o.z-vC.z)];beep(600,.05,'sine',.06)}buildUI();return}
  const k=near(e);if(!k){tapF=nearF(e);return}if(rmode===1){focus_(k);return}k.rd=null;k.to=k.p.clone();k.to.z=clamp(k.p.z,0,2);held=k;pl.setFromNormalAndCoplanarPoint(vA.set(0,0,1),k.to);tr=[[e.clientX,e.clientY,performance.now()]]}
function roomMove(e){const dx=e.clientX-lx,dy=e.clientY-ly;moved+=Math.abs(dx)+Math.abs(dy);lx=e.clientX;ly=e.clientY;
  if(fc){fc.wy=dx*.375;fc.wx=dy*.375;spinF(dx*.012,dy*.012);return}
  if(dragF){rc.setFromCamera(ndc(e),camera);if(rc.ray.intersectPlane(pl,vC)){dragF.x=vC.x+dragF.off[0];if(dragF.it.wall)dragF.y=vC.y+dragF.off[1];else dragF.z=vC.z+dragF.off[1];place(dragF);colF()}return}
  if(held){grabTo(e);tr.push([e.clientX,e.clientY,performance.now()]);if(tr.length>7)tr.shift()}}
function roomUp(e){if(dragF){dragF=null;save();return}if(tapF&&moved<10){tapF.it.tap?.(tapF);if(!tapF.it.tap)$('rm').textContent=`${tapF.it.n}: ${tapF.it.d.toLowerCase()}.`}tapF=null;
  if(fc||!held)return;const k=held;held=null;const a=tr[0],now=performance.now(),dt=Math.max(.016,(now-a[2])/1000),pp=2*Math.tan(15*Math.PI/180)*camera.position.distanceTo(k.p)/H;
  if(moved<8){k.u.set(rnd(-.6,.6),moon?3:6.2,rnd(-.4,.4));k.w.set(0,rnd(0,1)<.5?14:-14,0);k.sv+=2.5;bub(k,TALK[Math.random()*TALK.length|0]);beep(700,.12,'sine',.1,1200);return}
  const vx=clamp((e.clientX-a[0])*pp/dt,-13,13),vy=clamp(-(e.clientY-a[1])*pp/dt,-13,13);k.u.set(vx,vy,-Math.max(0,vy)*.42);k.w.set(-vy*.8,vx*.4,-vx*1.1);if(Math.hypot(vx,vy)>6){bub(k,'Bay nè!');beep(400,.2,'sine',.08,900)}}
/* ngắm từng bé */
const rveil=put(new THREE.PlaneGeometry(60,60),flat('#4a1430',{transparent:true,opacity:.62,depthWrite:false}),0,2.5,4,room,0);rveil.visible=false;
function focus_(k){fc={k,v:k.v,wx:0,wy:0};setF(k.v);$('rp').hidden=true;$('fc').hidden=false;rveil.visible=true;$('bb').style.opacity=0;beep(800,.1,'sine',.08,1100);$('fx').focus({preventScroll:true})}
function setF(v){const q=fc.m?fc.m.quaternion.clone():null;if(fc.m)room.remove(fc.m);fc.v=v;const t=fc.k.t,m=fc.m=figure(t,v);if(luxE(v))m.add(sparks());m.position.set(0,2.75,5.4);if(q)m.quaternion.copy(q);room.add(m);
  $('fn').textContent=t.n;$('ft').textContent=`${EYE[v].n}, bộ ${BOX[t.box].n}. Kéo ngang dọc để xoay bé.`;$('fe').innerHTML=EO.map(i=>[EYE[i],i]).map(([e,i])=>S.eb[t.n]?.[i]?`<button data-v="${i}" aria-label="${e.n}" aria-pressed="${i===v}" style="padding:0;width:62px;height:62px;border-radius:16px;background:${i===v?'#ffc935':'#fff1ec'}"><img src="${thumb(t,i)}" alt=""></button>`:'').join('')}
function spinF(a,b){fc.m.quaternion.premultiply(qA.setFromAxisAngle(vA.set(0,1,0),a)).premultiply(qA.setFromAxisAngle(vA.set(1,0,0),b))}
$('fe').onclick=e=>{const b=e.target.closest('button');if(b)setF(+b.dataset.v)};
$('fx').onclick=()=>{if(!fc)return;room.remove(fc.m);fc=null;rveil.visible=false;$('fc').hidden=true;$('rp').hidden=false};
const selR=put(new THREE.RingGeometry(.92,1,48),flat('#ffc935',{transparent:true,opacity:.95,depthTest:false}),0,0,0,room,0);selR.renderOrder=9;selR.visible=false;
let nt=0;
function drawRoom(dt){
  racc+=dt;while(racc>=1/120){racc-=1/120;if(!fc)roomStep(1/120)}
  party_=Math.max(0,party_-dt);nt=lerp(nt,night?1:0,Math.min(1,dt*6));hemi.intensity=lerp(.55,.16,nt);ql.intensity=lerp(.95,.22,nt);room.environment=scene.environment;wMat.color.set('#f6f6f6').multiplyScalar(1-nt*.55);fMat.color.set('#fff').multiplyScalar(1-nt*.5);if(party_)hemi.color.setHSL((clock*.5)%1,.8,.7);else hemi.color.set('#fff');
  const lp=furn.find(o=>o.it.id==='den');lampL.intensity=lp?nt*14:0;if(lp)lampL.position.set(lp.x,1.9,lp.z+.3);
  for(const k of kids){k.m.position.set(k.p.x,k.p.y-k.s*KR*.5,k.p.z);const q=k.s;k.m.scale.set(KR*(1+q*.4),KR*(1-q),KR*(1+q*.4));const s=k.m.getObjectByName('sp');if(s)s.rotation.y=clock}
  selR.visible=rmode===2&&!!pickF;if(selR.visible){const o=pickF,w=o.it.wall;selR.position.set(o.x,w?o.y:.06,w?-RZ+.25:o.z);selR.rotation.x=w?0:-Math.PI/2;selR.scale.setScalar((w?.8:1.25)+Math.sin(clock*5)*.04)}
  if(fc){if(!dg){spinF(fc.wy*dt,fc.wx*dt);fc.wx*=Math.exp(-dt*2.4);fc.wy=lerp(fc.wy,.22,1-Math.exp(-dt*1.2))}fc.m.scale.setScalar(1.05);const s=fc.m.getObjectByName('sp');if(s)s.rotation.y=clock}
  if(bubT>0&&bubK){bubT-=dt;vA.copy(bubK.p);vA.y+=KR*1.9;vA.project(camera);const b=$('bb');b.style.transform=`translate(${clamp((vA.x+1)/2*W-b.offsetWidth/2,8,W-b.offsetWidth-8)}px,${(1-vA.y)/2*H-40}px)`;if(bubT<=0)b.style.opacity=0}}
function camRoom(top,t){const bot=(fc?$('fc'):$('rp')).offsetHeight,ah=Math.max(150,H-top-bot),d=Math.max(6.6/(2*t)*H/ah,(fc?5.6:6.9)/(2*t*camera.aspect))+(fc?3.9:2.4);camera.position.set(0,rmode===2&&!fc?6.4:4.3,d);camera.lookAt(0,rmode===2&&!fc?1.9:2.35,0);camera.setViewOffset(W,H,0,(bot-top)/2,W,H)}
/* nút */
const RM=['Kéo rồi thả để chọi. Chạm bé cho nhảy, chạm đồ chơi để bật.','Chạm vào một bé để ngắm gần và xoay.','Chạm một món rồi kéo để dời chỗ.'];
function buildUI(){const e=rmode===2;$('r1').hidden=e;$('r2').hidden=!e;$('ro').disabled=$('rc').disabled=!pickF;$('ro').hidden=!!pickF?.it.wall;$('rm').textContent=e&&pickF?`Đang chọn ${pickF.it.n}. Kéo để dời, hoặc xoay, cất.`:e&&!furn.length?'Phòng chưa có đồ. Mở kho hoặc ghé tiệm nội thất nhé.':RM[rmode]}
function setMode(i){if(act)stopAct(1);rmode=i;pickF=null;document.querySelectorAll('#rv button').forEach((x,k)=>x.setAttribute('aria-pressed',k===i));buildUI()}
$('rv').onclick=e=>{const b=e.target.closest('button');if(b)setMode(+b.dataset.r)};
$('ro').onclick=()=>{if(!pickF)return;pickF.r=(pickF.r+1)%4;place(pickF);colF();save();beep(500,.06,'sine',.06,700)};
$('rc').onclick=()=>{if(!pickF)return;const o=pickF,f=cur().f;f.splice(f.indexOf(o.dat),1);S.home.inv[o.it.id]=(S.home.inv[o.it.id]||0)+1;room.remove(o.g);furn=furn.filter(x=>x!==o);if(o.it.id==='den'||o.it.id==='disco')night=false;pickF=null;colF();save();buildUI();$('rm').textContent=`Đã cất ${o.it.n} vào kho.`};
$('ru').onclick=()=>{$('da').close();for(const k of kids){k.rd=null;k.u.set(rnd(-4,4),rnd(7,11)*(moon?.55:1),rnd(-3,3));k.w.set(rnd(-9,9),rnd(-9,9),rnd(-9,9))}beep(300,.3,'sine',.12,900);if(kids[0])bub(kids[Math.random()*kids.length|0],'Á á á')};
$('rg').onclick=()=>{$('da').close();moon=!moon;$('rg').setAttribute('aria-pressed',moon);$('rg').style.background=moon?'#ffc935':'';$('rm').textContent=moon?'Trọng lực mặt trăng, bay lơ lửng luôn!':'Về lại trái đất rồi.'};
$('rr_').onclick=e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.o;if(!S.home.open[i]){$('rm').textContent=`${RNAME[i]} còn khoá. Mở bằng điểm ở tiệm nội thất nhé.`;return}if(fc)$('fx').onclick();S.home.r=i;save();buildRoom();buildUI();for(const k of kids){k.p.set(rnd(-1.8,1.8),rnd(3,5.4),rnd(0,2.2));k.u.set(0,0,0)}beep(600,.1,'sine',.07,900)};
function pickUI(){const l=FIG.flatMap(t=>(S.eb[t.n]||[]).map((n,v)=>n?[t,v]:0).filter(x=>x));$('rs').textContent=l.length?`Trong phòng: ${S.room.length}/10 bé.`:'';$('rl').innerHTML=l.map(([t,v])=>{const on=S.room.some(([a,b])=>a===t.n&&b===v);return `<li class="${on?'on':''}"><button data-n="${t.n}" data-v="${v}" aria-pressed="${on}"><img src="${thumb(t,v)}" alt="">${t.n}<small>${EYE[v].n}</small></button></li>`}).join('')||'<li style="grid-column:1/-1;padding:24px 12px">Chưa có bé blind box nào. Đổi thú lấy hộp trước rồi quay lại nhé.</li>'}
$('rk').onclick=()=>{pickUI();$('dr').showModal()};
$('rl').onclick=e=>{const b=e.target.closest('button');if(!b)return;const n=b.dataset.n,v=+b.dataset.v,i=S.room.findIndex(([a,q])=>a===n&&q===v);if(i>=0)S.room.splice(i,1);else if(S.room.length<10)S.room.push([n,v]);else{$('rs').textContent='Phòng chật rồi, bớt một bé ra trước nhé (10/10).';return}save();roomSync();const y=$('dr').scrollTop;pickUI();$('dr').scrollTop=y;$('rl').querySelector(`[data-n="${n}"][data-v="${v}"]`)?.focus({preventScroll:true})};
/* ================= Hoạt động trong phòng ================= */
let act=null,food=[],bbl=[],race=null,dance=0,dnT=0,dnI=0;const lim=()=>{const d=new Date(),y=d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate();if(S.hd!==y){S.hd=y;S.hc=0;S.ac=0}return 5-S.ac};
const prize_=(n,m)=>{let t='';if(lim()>0){S.ac++;S.xu+=n;t=` +${n} xu (hôm nay ${S.ac}/5 lần thưởng)`;save();ui()}else t=' Hôm nay nhận đủ thưởng rồi, chơi cho vui nha.';$('rm').textContent=m+t;tune([659,784,1047]);if(!calm)party(60)};
const FD=[()=>{const g=new THREE.Group();P3(g,bit,Q('#e8384f',.4),0,0,0,[.19,.18,.19]);P3(g,cyl(.015,.015,.12,5),Q('#7a4a28'),0,.2,0);return g},()=>{const g=new THREE.Group();const t=P3(g,new THREE.TorusGeometry(.13,.075,10,24),Q('#ff8fb7',.4),0,0,0);t.rotation.x=1.2;return g},()=>{const g=new THREE.Group();P3(g,cone,Q('#ff8a2b',.5),0,0,0,[.1,.42,.1]).rotation.z=2.2;P3(g,bit,Q('#5fb85a'),.17,.13,0,[.08,.08,.06]);return g},()=>{const g=new THREE.Group();P3(g,cyl(.18,.18,.07,20),Q('#d99a5b',.8),0,0,0).rotation.x=1.2;for(let i=0;i<4;i++)P3(g,bit,Q('#5c3520'),Math.cos(i*1.6)*.09,Math.sin(i*1.6)*.09,.06,[.03,.03,.03]);return g}];
function stopAct(q){act=null;for(const f of food)room.remove(f.m);food=[];for(const b of bbl)room.remove(b.m);bbl=[];race=null;for(const k of kids)k.rc=0;$('ax').hidden=true;if(!q)$('rm').textContent=RM[rmode]}
function startAct(a){$('da').close();stopAct(1);setMode(0);if(a==='feed'){act='feed';$('rm').textContent='Chạm vào chỗ trống để thả đồ ăn, mấy bé sẽ chạy tới giành.';$('ax').hidden=false}
  else if(a==='race'){if(kids.length<2){$('rm').textContent='Cần ít nhất 2 bé trong phòng để thi chạy.';return}act='race';race={p:0,t:0,w:null};kids.forEach((k,i)=>{k.rd=null;k.rc=1;k.sp=rnd(.85,1.15);k.p.set(-RX+KR+.05,KR,lerp(-1.6,2.5,(i+.5)/kids.length));k.u.set(0,0,0);k.w.set(0,0,0)});$('rm').textContent='Chạm vào bé bạn cổ vũ để bắt đầu!';$('ax').hidden=false}
  else if(a==='pop'){act='pop';popN=0;popT=20;$('rm').textContent='20 giây, chọt bể thật nhiều bong bóng!';$('ax').hidden=false}
  else if(a==='dance'){dance=12;dnT=0;dnI=0;night=true;$('rm').textContent='Lên nhạc, quẩy thôi!'}}
let popN=0,popT=0;
const bMat=['#ffd0e4','#cfeaff','#e3ffd6','#fff1c2'].map(c=>std(c,.02,{transparent:true,opacity:.5,envMapIntensity:2.2,depthWrite:false}));
function actDown(e){ // trả về true nếu đã xử lý
  if(act==='feed'){if(near(e))return false;rc.setFromCamera(ndc(e),camera);pl.setFromNormalAndCoplanarPoint(vA.set(0,0,1),vB.set(0,0,1.1));if(!rc.ray.intersectPlane(pl,vC)||food.length>7)return true;const m=FD[Math.random()*FD.length|0]();m.position.set(clamp(vC.x,-RX+.4,RX-.4),clamp(vC.y,.3,5.6),rnd(.2,2));room.add(m);food.push({m,v:0,t:0});beep(600,.1,'sine',.07,420);return true}
  if(act==='race'){if(race.p)return true;const k=near(e);if(k){race.p=1;race.w=k;race.t=-1.8;bub(k,'Để tui!');$('rm').textContent=`Cổ vũ ${k.t.n}! Ba, hai, một...`;[440,440,440,880].forEach((f,i)=>beep(f,.14,'square',.05,f,i*.6))}return true}
  if(act==='pop'){rc.setFromCamera(ndc(e),camera);let b=null;for(const x of bbl)if(rc.ray.distanceToPoint(x.m.position)<x.r*1.25){b=x;break}if(b){room.remove(b.m);bbl=bbl.filter(x=>x!==b);popN++;beep(700+Math.random()*900,.06,'sine',.14,2200);$('rm').textContent=`${popN} bong bóng, còn ${Math.ceil(popT)} giây`;for(const k of kids)if(!k.rd&&k.p.distanceTo(b.m.position)<1.4){k.u.y+=3;bub(k,'Bộp!')}}return true}
  return false}
function actStep(h){
  if(act==='feed'||food.length){for(const f of food){const p=f.m.position;f.t+=h;f.v-=12*h;p.y+=f.v*h;if(p.y<.2){p.y=.2;f.v*=-.35}f.m.rotation.y+=h;let b=null,bd=99;for(const k of kids)if(!k.rd&&k!==held){const d=k.p.distanceTo(p);if(d<bd){bd=d;b=k}}
      if(b){if(bd<KR+.22){f.o=1;room.remove(f.m);b.sv+=3;b.u.y=3;bub(b,['Ngon quá!','Măm măm','Thêm nữa!','No căng'][Math.random()*4|0]);beep(300,.08,'square',.05,500);beep(340,.08,'square',.05,540,.1)}}
      for(const k of kids)if(!k.rd&&k!==held&&k.p.y<KR+.2){const d=k.p.distanceTo(p);if(d<4){k.u.x+=(p.x-k.p.x)/d*7*h;k.u.z+=(p.z-k.p.z)/d*7*h}}}
    food=food.filter(f=>!f.o)}
  if(race?.p===1){race.t+=h;if(race.t<0){for(const k of kids)if(k.rc){k.u.x=0;k.p.x=-RX+KR+.05}}else{let win_=null;for(const k of kids)if(k.rc){k.u.x+=k.sp*rnd(.2,5.4)*h;k.u.x=Math.min(k.u.x,2.6);k.u.z*=.9;if(Math.random()<h*2.2){k.u.y=rnd(2,3.4)}if(Math.random()<h*.35){k.u.x*=.25;bub(k,'Ối vấp!')}if(k.p.x>RX-KR-.12&&(!win_||k.p.x>win_.p.x))win_=k}
      if(win_){const w=race.w===win_,n=win_.t.n;race.p=2;bub(win_,'Dô địch!');for(const k of kids)k.rc=0;if(w)prize_(3,`${n} về nhất, bạn đoán trúng!`);else{$('rm').textContent=`${n} về nhất! ${race.w.t.n} cố lên lần sau nha.`;tune([523,494,440])}act=null;race=null;$('ax').hidden=true}}}
  if(act==='pop'){popT-=h;if(bbl.length<9&&Math.random()<h*4){const r=rnd(.2,.42),m=new THREE.Mesh(bit,bMat[Math.random()*4|0]);m.scale.setScalar(r);m.position.set(rnd(-2.6,2.6),-.2,rnd(.2,2.6));room.add(m);bbl.push({m,r,v:rnd(.9,1.9),a:rnd(0,6)})}
    for(const b of bbl){b.m.position.y+=b.v*h;b.a+=h*2;b.m.position.x+=Math.sin(b.a)*.4*h;if(b.m.position.y>6.4){room.remove(b.m);b.o=1}}bbl=bbl.filter(b=>!b.o);
    if(popT<=0){const n=popN;stopAct(1);if(n>=8)prize_(Math.min(5,n>>2),`Chọt bể ${n} bong bóng!`);else $('rm').textContent=`Được ${n} bong bóng. Trên 8 cái là có thưởng nha.`}}
  if(dance>0){dance-=h;dnT-=h;party_=.5;if(dnT<=0){dnT=.23;const f=(dnI>>4)%2?SONG[dnI%16]:TUNE2[dnI%16];if(f){beep(f,.2,'triangle',.08);if(dnI%2===0)beep(110,.12,'sine',.13,55)}if(dnI%2===0)kids.forEach((k,i)=>{if(k.rd||k===held)return;if(k.p.y<KR+.3){k.u.y=moon?1.4:3;k.w.y=(dnI%8<4?1:-1)*7;k.u.x+=((dnI%4<2?1:-1)*(i%2?1:-1))*1.1}});dnI++}if(dance<=0){night=false;party_=0;$('rm').textContent='Hết bài rồi, mấy bé thở hổn hển.'}}}
$('ra').onclick=()=>{$('dal').textContent=`Hôm nay còn ${Math.max(0,lim())} lần nhận thưởng xu.`;$('da').showModal()};$('al').onclick=e=>{const b=e.target.closest('button');if(b?.dataset.a)startAct(b.dataset.a)};$('ax').onclick=()=>stopAct();

/* ---------- tiệm nội thất và kho ---------- */
const TN=['','Dễ thương','Cao cấp','Huyền thoại'],EP=[1,2,3,3,4,6,8,10,13,18,24,30],fval=(t,v)=>EP[EYE[v].o]+Math.round((BOX[t.box].lk-1)*3)+(t.k===7?4:0);
const gate=(tr,t,v)=>tr<2||(tr===2?EYE[v].o>=4||t.k===7:EYE[v].o>=7),GT=['','','cần ít nhất 1 bé mắt sao trở lên hoặc bé secret','cần ít nhất 1 bé mắt ruby trở lên'];
function ithumb(it){if(it.th)return it.th;if(it.mk){const g=new THREE.Group(),o={it,x:0,y:0,z:0,r:0,g};it.mk(g,o);const kk=kids,ff=furn;kids=[];furn=[];const nq=night;try{it.st?.(o,.016)}catch(e){}kids=kk;furn=ff;night=nq;const b=new THREE.Box3().setFromObject(g),c=b.getCenter(new V3()),r=b.getSize(new V3()).length()/2,w=new THREE.Group();g.position.sub(c);w.add(g);w.scale.setScalar(1.95/r);w.position.y=.3;w.rotation.set(it.wall?0:.32,it.wall?-.2:-.45,0);it.th=shot(w)}
  else{const c=document.createElement('canvas');c.width=c.height=160;const x=c.getContext('2d');x.beginPath();x.roundRect(14,14,132,132,24);x.clip();if(it.rm!=null){x.drawImage((wT[it.rm===1?3:2]||(wT[it.rm===1?3:2]=WT_[it.rm===1?3:2]())).image,0,0,256,256,0,0,160,110);x.drawImage((fT[it.rm+1]||(fT[it.rm+1]=FT_[it.rm+1]())).image,0,0,256,256,0,100,160,60)}else{const A=it.sty==='w'?wT:fT,F=it.sty==='w'?WT_:FT_,t=A[it.v]||(A[it.v]=F[it.v]());x.drawImage(t.image,0,0,256,256,0,0,160,160)}it.th=c.toDataURL()}return it.th}
const has=it=>it.rm!=null?S.home.open[it.rm]:it.sty==='w'?S.home.wl.includes(it.v):it.sty==='l'?S.home.fl.includes(it.v):0,cntI=id=>(S.home.inv[id]||0)+S.home.rooms.reduce((a,r)=>a+r.f.filter(f=>f[0]===id).length,0);
const purse=()=>FIG.reduce((a,t)=>a+(S.eb[t.n]||[]).reduce((b,n,v)=>b+n*fval(t,v),0),0);
function shopF(){$('hp').textContent=`Bạn đang có ${purse()} điểm. Mắt càng hiếm, hộp càng khó thì bé càng nhiều điểm. Mắt lé hộp thường được 2 điểm.`;
  $('hl').innerHTML=[1,2,3].map(tr=>`<h3>${TN[tr]}</h3>${tr>1?`<p>Mỗi món ${GT[tr]}.</p>`:''}<ul class="gr two">${ITEM.filter(i=>i.tr===tr).map(i=>{const h=has(i),n=i.mk?cntI(i.id):0;return `<li><img src="${ithumb(i)}" alt="">${n?`<i>×${n}</i>`:''}${i.n}<small>${i.d}</small>${i.at?`<small class="wh">Chỉ ở ${where(i)}</small>`:''}<button class="${h?'':'pri'}" data-i="${i.id}" ${h&&i.rm!=null?'disabled':''}>${h?(i.sty?'Dùng cho phòng này':'Đã mở'):i.p+' điểm'}</button></li>`}).join('')}</ul>`).join('')}
$('hl').onclick=e=>{const b=e.target.closest('button');if(!b)return;const it=IT[b.dataset.i];if(has(it)){useSty(it);$('dh').close();return}buyF(it)};
function useSty(it){if(it.sty==='w')cur().w=it.v;else if(it.sty==='l')cur().l=it.v;else return;save();buildRoom();$('rm').textContent=`Đã thay ${it.n}.`}
$('rs1').onclick=$('rs2').onclick=()=>{shopF();$('dh').showModal()};
function gainF(it){if(it.rm!=null)S.home.open[it.rm]=1;else if(it.sty)S.home[it.sty==='w'?'wl':'fl'].push(it.v);else S.home.inv[it.id]=(S.home.inv[it.id]||0)+1}
function putF(id){const f=cur().f,it=IT[id];if(f.length>=MAXF||it.at&&!it.at.includes(S.home.r))return false;const a=[id,it.wall?rnd8(rnd(-1.5,1),2):rnd8(rnd(-1.2,1.2),2),it.wall?3.2:1,0];f.push(a);S.home.inv[id]--;if(!S.home.inv[id])delete S.home.inv[id];const o=spawnF(a);furn.push(o);colF();save();setMode(2);pickF=o;buildUI();return true}
function storeUI(){const l=Object.keys(S.home.inv).map(i=>IT[i]);$('ks').textContent=`Phòng này đang bày ${cur().f.length}/${MAXF} món.`;$('kl').innerHTML=l.map(i=>`<li><button data-i="${i.id}"><img src="${ithumb(i)}" alt="">${i.n}<small>${i.at&&!i.at.includes(S.home.r)?'Để ở '+where(i):'Còn '+S.home.inv[i.id]}</small></button></li>`).join('')||'<li style="grid-column:1/-1;padding:24px 12px">Kho đang trống. Ghé tiệm nội thất đổi vài món nhé.</li>'}
$('rw_').onclick=()=>{storeUI();$('dk').showModal()};
$('kl').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(putF(b.dataset.i))$('dk').close();else if(IT[b.dataset.i].at&&!IT[b.dataset.i].at.includes(S.home.r))$('ks').textContent=`${IT[b.dataset.i].n} chỉ đặt được ở ${where(IT[b.dataset.i])}. Bạn qua phòng đó rồi mở kho nhé.`;else $('ks').textContent=`Phòng đã đủ ${MAXF} món, cất bớt một món trước nhé.`};
/* đổi bé lấy đồ */
let want=null,ft={};const fpool=()=>FIG.flatMap(t=>(S.eb[t.n]||[]).map((n,v)=>n?{t,v,n,key:t.n+'|'+v,p:fval(t,v)}:0).filter(x=>x)).sort((a,b)=>a.p-b.p||b.n-a.n);
function buyF(it){want=it;ft={};$('h2f').textContent='Đổi lấy '+it.n;$('fp').textContent=`Cần ${it.p} điểm${it.tr>1?', '+GT[it.tr]:''}. Bé đem đổi rồi vẫn còn dấu mắt trong bộ sưu tập.`;ftUI();$('df').showModal()}
const fsum=l=>l.reduce((a,x)=>a+(ft[x.key]|0)*x.p,0),fgate=l=>l.some(x=>ft[x.key]&&gate(want.tr,x.t,x.v));
function ftUI(){const l=fpool(),s=fsum(l),g=fgate(l)||want.tr<2,ok=s>=want.p&&g;$('fg').innerHTML=l.map(x=>{const n=ft[x.key]|0;return `<li class="${n?'on':''}"><img src="${thumb(x.t,x.v)}" alt=""><i>${n}/${x.n}</i>${x.t.n}<small>${EYE[x.v].n}, ${x.p} điểm</small><div class="st"><button data-k="${x.key}" data-d="-1" aria-label="Bớt ${x.t.n} ${EYE[x.v].n}">−</button><button data-k="${x.key}" data-d="1" aria-label="Thêm ${x.t.n} ${EYE[x.v].n}">+</button></div></li>`}).join('')||'<li style="grid-column:1/-1;padding:24px 12px">Chưa có bé blind box nào để đổi.</li>';
  $('fc_').innerHTML=`<span class="${s>=want.p?'ok':''}">${s}/${want.p} điểm</span>`+(want.tr>1?`<span class="${g?'ok':''}">${want.tr===2?'1 bé mắt sao trở lên hoặc secret':'1 bé mắt ruby trở lên'}</span>`:'');$('fb').disabled=!ok}
$('fg').onclick=e=>{const b=e.target.closest('button');if(!b)return;const l=fpool(),x=l.find(q=>q.key===b.dataset.k),d=+b.dataset.d;if(!x)return;ft[x.key]=clamp((ft[x.key]|0)+d,0,x.n);const y=$('df').scrollTop;ftUI();$('df').scrollTop=y;$('fg').querySelector(`[data-k="${x.key}"][data-d="${d}"]`)?.focus({preventScroll:true})};
$('fa').onclick=()=>{ft={};const l=fpool();if(want.tr>1){const q=l.find(x=>gate(want.tr,x.t,x.v));if(q)ft[q.key]=1}for(const keep of[1,0])for(const x of l){if(!keep&&S.room.some(([n,v])=>n===x.t.n&&v===x.v)&&l.some(y=>y!==x&&y.t.k!==7&&y.p<=x.p+2&&(ft[y.key]|0)<y.n&&!S.room.some(([n,v])=>n===y.t.n&&v===y.v)))continue;while(fsum(l)<want.p&&(ft[x.key]|0)<x.n-keep)ft[x.key]=(ft[x.key]|0)+1}for(const x of l)while(fsum(l)<want.p&&(ft[x.key]|0)<x.n)ft[x.key]=(ft[x.key]|0)+1;
  for(const x of l)while(ft[x.key]&&fsum(l)-x.p>=want.p){ft[x.key]--;if(want.tr>1&&!fgate(l)){ft[x.key]++;break}} // bỏ bớt con thừa
  ftUI()};
$('fb').onclick=()=>{const l=fpool();if(fsum(l)<want.p||!(want.tr<2||fgate(l)))return;for(const x of l)if(ft[x.key])S.eb[x.t.n][x.v]-=ft[x.key];const it=want;gainF(it);save();roomSync();$('df').close();$('dh').close();tune([523,659,784,1047,1319]);if(!calm)party(80);
  if(it.rm!=null){S.home.r=it.rm;save();buildRoom();$('rm').textContent=`Mở khoá ${it.n}! Bày biện thôi.`}else if(it.sty)useSty(it);else if(!putF(it.id)){$('rm').textContent=it.at&&!it.at.includes(S.home.r)?`${it.n} đã vào kho. Món này chỉ đặt ở ${where(it)}.`:`${it.n} đã vào kho vì phòng đủ ${MAXF} món.`}else $('rm').textContent=`Có ${it.n} rồi! Kéo để đặt vào chỗ bạn thích.`};

/* ---------- vật lý khối rắn của máy đẩy xu (Rapier) ---------- */
const PS={PX:2.4,ZE:1.9,ZB:-1.75,PT:.34,CR:.235,CH:.075,GZ:1.25,CHZ:-1.63,LIP:.03,ST:.6,SP:1.9,FD:.14,FC:.24,SY:1.72,DY:5.6},SW=PS.PX/4,sX=i=>-PS.PX+(i+.5)*SW;
const PMILL=[[-1.12,3.68,-1],[1.12,3.68,1]],PBUMP=[[-1.5,4.72,.2],[0,4.68,.24],[1.5,4.72,.2],[0,3.68,.22]];
const PEG=[];for(const[y,o]of[[2.1,.4],[2.53,0],[2.96,.4],[4.32,.4],[5.13,.4]])for(let i=-3;i<=3;i++){let x=i*.8+o;if(Math.abs(Math.abs(x)-2)<.01)x*=.92;if(Math.abs(x)<2.41&&!PBUMP.some(b=>Math.hypot(b[0]-x,b[1]-y)<b[2]+.54)&&!PMILL.some(b=>Math.hypot(b[0]-x,b[1]-y)<.5))PEG.push([x,y,Math.abs(x)>2.3?.11:.035])}for(const s of[-1,1])PEG.push([s*2.4,3.62,.2]);
const BR=[.2,.22,.24,.265,.29,.32];
class Push{
  constructor(R){this.R=R;const w=this.w=new R.World({x:0,y:-19,z:0});w.timestep=1/60;w.numSolverIterations=4;this.t=0;this.l=[];this.pw=0;this.pe=0;this.ev=[];
    const fix=(hx,hy,hz,x,y,z,f=.35,e=0)=>w.createCollider(R.ColliderDesc.cuboid(hx,hy,hz).setTranslation(x,y,z).setFriction(f).setRestitution(e)),{PX,ZE,ZB,PT,GZ,CHZ,LIP}=PS,Q={x:.7071,y:0,z:0,w:.7071};
    fix(PX,.5,2.5,0,-.5,ZE-2.5,PS.FD);fix(PX,LIP,.03,0,0,ZE-.03,.3); // sàn và gờ mép
    for(const s of[-1,1]){fix(.1,3.4,(GZ+4)/2,s*(PX+.1),3,GZ-(GZ+4)/2,.1,.3);fix(.1,.5,.06,s*(PX+.1),-.05,ZE-.05,.1);fix(.1,1.0,.5,s*(PX+.1),1.72,ZE-.5,.1)}
    fix(PX,3,.1,0,PT+.03+3,ZB-.1,.08); // vách gạt phía sau
    fix(PX,2.35,.02,0,3.6,CHZ+.12,.04); // tấm kính ép bảng đinh
    const cyl=(x,y,r,e)=>w.createCollider(R.ColliderDesc.cylinder(.09,r).setTranslation(x,y,CHZ-.02).setRotation(Q).setFriction(.05).setRestitution(e));
    for(const[x,y,r]of PEG)cyl(x,y,r,.62);for(const[x,y,r]of PBUMP)cyl(x,y,r,.8);
    for(let i=1;i<8;i++){fix(.018,.2,.09,-PX+i*SW,1.5,CHZ-.02,.03,.3);cyl(-PX+i*SW,PS.SY,.03,.6)}
    this.mill=PMILL.map(([x,y])=>{const b=w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(x,y,CHZ-.02));for(const a of[0,Math.PI/2])w.createCollider(R.ColliderDesc.cuboid(.4,.03,.085).setRotation({x:0,y:0,z:Math.sin(a/2),w:Math.cos(a/2)}).setFriction(.2).setRestitution(.5),b);return b});this.ma=[0,.6];
    fix(PX,.02,2.6,0,6.2,ZE-2.4,.1);
    this.p=w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(0,PT/2+.004,this.z(0)));w.createCollider(R.ColliderDesc.cuboid(PX-.01,PT/2-.004,1.6).setFriction(.5),this.p)}
  z(t){return -.12+Math.sin(t*PS.SP)*PS.ST-1.6+(this.pe||0)*.5*(.5+.5*Math.sin(t*PS.SP))}
  coin(x,y,z,up){const R=this.R,d=R.RigidBodyDesc.dynamic().setTranslation(x,y,z).setLinearDamping(.05).setAngularDamping(.35);if(up)d.setRotation({x:.7071,y:0,z:0,w:.7071}).setCcdEnabled(true);const b=this.w.createRigidBody(d);this.w.createCollider(R.ColliderDesc.cylinder(PS.CH/2,PS.CR).setFriction(PS.FC).setRestitution(.18).setDensity(4),b);const c={b,k:-1};this.l.push(c);return c}
  drop(x){const c=this.coin(x,PS.DY,PS.CHZ-.02,true);c.f=1;c.a=c.s=0;c.v=0;c.b.setLinvel({x:(Math.random()-.5)*2.4,y:-1,z:0},true);return c}
  ball(x,y,z,k){const R=this.R,b=this.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(x,y,z).setLinearDamping(.5).setAngularDamping(2.2));this.w.createCollider(R.ColliderDesc.ball(BR[k]).setFriction(.5).setRestitution(.25).setDensity(1.3),b);const c={b,k};this.l.push(c);return c}
  step(){this.t+=1/60;if(this.pw>0)this.pw-=1/60;this.pe+=((this.pw>0?1:0)-this.pe)*.04;this.p.setNextKinematicTranslation({x:0,y:PS.PT/2+.004,z:this.z(this.t)});
    this.mill.forEach((b,i)=>{this.ma[i]+=PMILL[i][2]*(2.4+Math.sin(this.t*.8+i*2)*1.8)/60;b.setNextKinematicRotation({x:0,y:0,z:Math.sin(this.ma[i]/2),w:Math.cos(this.ma[i]/2)})});this.w.step();const o=[];
    for(const c of this.l){const p=c.b.translation();
      if(c.f){const v=c.b.linvel(),sp=Math.hypot(v.x,v.y);c.a++;c.h=Math.max(0,(c.h||0)-1); // xu đang lăn trên bảng đinh
        if(Math.hypot(v.x-(c.vx||0),v.y-(c.v||0)+.32)>1.6)this.ev.push(['t']);
        for(let i=0;i<4;i++){const q=PBUMP[i],dx=p.x-q[0],dy=p.y-q[1],d=Math.hypot(dx,dy);if(d<q[2]+PS.CR+.04&&!c.h&&c.a<420){const a=Math.atan2(dy,dx)+(Math.random()-.5)*.7,k=2.4+Math.random()*1.6;c.b.setLinvel({x:Math.cos(a)*k,y:Math.sin(a)*k,z:0},true);c.h=9;this.ev.push(['b',i]);break}}
        c.s=sp<.35?c.s+1:0;if(c.s>25||c.a>700){c.s=0;c.b.setLinvel({x:(Math.random()-.5)*5,y:c.a>300?-2:2.5,z:0},true);if(c.a>700){c.a=500;c.b.setTranslation({x:sX(Math.random()*8|0),y:1.62,z:PS.CHZ-.02},true)}}
        const w=c.b.linvel();c.vx=w.x;c.v=w.y;
        if(p.y<1.42){c.f=0;c.a=0;this.ev.push(['s',Math.max(0,Math.min(7,Math.floor((p.x+PS.PX)/SW))),c])}}
      else if(p.y>1.0&&p.z<PS.CHZ+.12){if((c.a=(c.a||0)+1)>80){c.a=0;c.b.setTranslation({x:p.x*.9,y:1.1,z:PS.CHZ+.75},true)}}
      if(p.y<-.55&&!c.g){c.g=p.z>PS.ZE-.12&&Math.abs(p.x)<PS.PX+.06?1:2;c.o=1}if(p.y<-2.2||!(Math.abs(p.x)<9))c.x=1}
    this.l=this.l.filter(c=>{if(c.o){c.o=0;o.push(c)}if(c.x){(this.dead=this.dead||[]).push(c);this.w.removeRigidBody(c.b);return false}return true});return o}
  shake(n){const a=n*Math.PI*2;for(const c of this.l)if(!c.f){const m=c.b.mass();c.b.applyImpulse({x:Math.cos(a)*.55*m,y:(.5+Math.random()*.7)*m,z:(Math.sin(a)*.3+.45)*m},true)}}
  thump(x,z,r,k){for(const c of this.l){if(c.f)continue;const p=c.b.translation(),dx=p.x-x,dz=p.z-z,d=Math.hypot(dx,dz);if(d<r&&p.y<1.4){const m=c.b.mass()*k*(1-d/r*.6);c.b.applyImpulse({x:dx*.6*m,y:2.1*m,z:1.5*m},true)}}}
  fill(){const{PX,CR}=PS;for(let l=0;l<5;l++)for(let j=0;j<3;j++)for(let i=0;i<9;i++){const x=-2.05+i*.505+(l%2)*.06,z=PS.ZE-.33-j*.5;if(z>.5&&Math.abs(x)<PX-CR&&Math.random()<(l<2?1:.72))this.coin(x,.06+l*.1,z)}
    for(let l=0;l<2;l++)for(let i=0;i<8;i++)this.coin(-2.05+i*.58,PS.PT+.08+l*.1,-1.1+l*.3);for(let i=0;i<300;i++)this.step();for(let k=0;k<90;k++){this.coin((Math.random()*2-1)*2,1.0,-1.1+Math.random()*.5);for(let i=0;i<8;i++)this.step()}for(let i=0;i<120;i++)this.step()}
}
/* ================= Dùng chung cho hai máy ================= */
const mkScene=(sky,gnd,key)=>{const s=new THREE.Scene();s.environment=scene.environment;s.add(new THREE.HemisphereLight(sky,gnd,.45));const l=new THREE.DirectionalLight('#fff4e2',key);l.position.set(-3,9,8);l.castShadow=true;l.shadow.mapSize.set(1024,1024);Object.assign(l.shadow.camera,{left:-5,right:5,top:6,bottom:-5,near:2,far:26});l.shadow.bias=-.0006;l.shadow.normalBias=.02;s.add(l);return s};
const backdrop=(s,a,b,f,y=-3)=>{const m=tex(512,64,(c,w,h)=>{c.fillStyle=a;c.fillRect(0,0,w,h);c.fillStyle=b;c.fillRect(0,0,w/2,h)});m.wrapS=THREE.RepeatWrapping;m.repeat.set(16,1);put(new THREE.PlaneGeometry(70,50),flat('#fff',{map:m}),0,4,-7,s,0);const g=put(new THREE.PlaneGeometry(70,50),std(f,.9),0,y,10,s);g.rotation.x=-Math.PI/2};
const VN=n=>String(n).replace(/\B(?=(\d{3})+$)/g,'.'),ptsUI=()=>document.querySelectorAll('.dm').forEach(e=>e.textContent=VN(S.dm)),addP=n=>{S.dm+=n;ptsUI()};
const label=(txt,w,h,col,bg)=>tex(w,h,c=>{if(bg){c.fillStyle=bg;c.fillRect(0,0,w,h)}c.fillStyle=col;let z=h*.8;c.textAlign='center';c.textBaseline='middle';do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=2}while(c.measureText(txt).width>w*.92);c.fillText(txt,w/2,h*.55)});
/* chữ điểm bay lên */
const FL_=[];function flo(par,txt,x,y,z,col='#fff',sk=1){const k=txt+col;FLT[k]=FLT[k]||label(txt,160,64,col);let o=FL_.find(f=>f.t<=0);if(!o){if(FL_.length>13)return;o={m:new THREE.Mesh(new THREE.PlaneGeometry(.75,.3),flat('#fff',{transparent:true,depthTest:false})),t:0};o.m.renderOrder=20;FL_.push(o)}o.m.material.map=FLT[k];o.m.material.needsUpdate=true;par.add(o.m);o.m.scale.setScalar(sk);o.m.position.set(x,y,z);o.t=1}
const FLT={},floTick=dt=>{for(const f of FL_)if(f.t>0){f.t-=dt*1.3;f.m.position.y+=dt*.7;f.m.material.opacity=Math.min(1,Math.max(0,f.t)*2.2);f.m.visible=f.t>0}};

/* ================= Bắn bi: mỗi lần một viên, máy tự chọn 1 đến 4 ô sáng ================= */
const pinS=mkScene('#fff','#ffe6a8',.8);backdrop(pinS,'#ff9d6c','#ffab7d','#c9553f');
const MB={x0:-2.5,w:2.08,ay:4.5,r:.12,g:9.5,pin:[],sw:(2.08+2.5)/9,HOLE:[-.21,2.95,.2],OUT:[-.21,6.15],VX:[-.21,4.12,.62]},BC=['#ff5f7f','#ffc935','#4fb8ec','#7fd16a','#b67bef','#ff944d'];
const TIER={4:['ve','Blind box, mắt nào cũng có thể ra','#54f0ff'],3:['vx','Blind box mắt nước trở lên','#3fd18a'],2:['vg','Blind box mắt ruby trở lên','#ff4d79'],1:['vk','Blind box mắt kim cương trở lên','#ffc21f']};
const slotX=i=>MB.x0+(i+.5)*MB.sw,board=new THREE.Group();board.position.set(0,-.6,0);board.rotation.x=-.3;pinS.add(board);
const BUMP=[[-1.35,5.0,.29],[.93,5.0,.29],[-.21,5.45,.24]],MILL=[[-1.35,3.55,1],[.93,3.55,-1]],SLING=[[[-2.5,2.75],[-2.0,2.2],[-2.5,1.95]],[[2.08,2.75],[1.58,2.2],[2.08,1.95]]],STARS=[[-1.95,4.35],[1.55,4.35],[-.21,4.75],[-1.0,6.0],[.6,6.0]];
for(let r=0;r<5;r++)for(let i=0;i<10;i++){const x=-2.23+i*.505+(r%2)*.25,y=1.18+[0,.42,1.32,1.74,2.2][r];if(x>1.98||x>1.5&&y>1.7&&y<2.95||x<-1.92&&y>1.7&&y<2.95||Math.hypot(x+.21,y-2.95)<.55||MILL.some(m=>Math.hypot(x-m[0],y-m[1])<.72))continue;MB.pin.push([x,y,.045])}
const hitL=[];{ // dựng bàn bi
  const art=tex(1024,1434,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#3a2f8f');g.addColorStop(.55,'#8a5fd0');g.addColorStop(1,'#ff9fb5');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#fff3b0';for(let i=0;i<60;i++){const x=(i*173)%w,y=(i*97)%(h*.62),r=i%7?3:7;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}c.beginPath();c.arc(512,560,330,0,TAU);c.fillStyle='#ffe9a0';c.fill();c.fillStyle='#ffdb7a';for(const[x,y,r]of[[380,430,46],[660,520,60],[470,720,38],[640,730,30]]){c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}c.fillStyle='#6b47b8';c.beginPath();c.ellipse(230,h-90,420,230,0,0,TAU);c.fill();c.fillStyle='#5a3aa5';c.beginPath();c.ellipse(860,h-70,460,220,0,0,TAU);c.fill()});MB.art=art;
  const S_=new THREE.Shape();S_.moveTo(-2.62,-.1);S_.lineTo(2.62,-.1);S_.lineTo(2.62,MB.ay);S_.absarc(0,MB.ay,2.62,0,Math.PI);S_.lineTo(-2.62,-.1);const fg=new THREE.ShapeGeometry(S_,40),uv=fg.attributes.uv,ps=fg.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,(ps.getX(i)+2.62)/5.24,(ps.getY(i)+.1)/7.22);put(fg,std('#fff',.6,{map:art,envMapIntensity:.25}),0,0,0,board);
  const yel=std('#ffc52e',.3),wh=std('#fffaf0',.35),pink=std('#ff5f9a',.3),pts=[];for(let i=0;i<=4;i++)pts.push(new V3(-2.66,-.1+i*1.1,.12));for(let i=1;i<20;i++){const a=Math.PI-i/20*Math.PI;pts.push(new V3(Math.cos(a)*2.66,MB.ay+Math.sin(a)*2.66,.12))}for(let i=4;i>=0;i--)pts.push(new V3(2.66,-.1+i*1.1,.12));
  const rim=new THREE.CatmullRomCurve3(pts);put(new THREE.TubeGeometry(rim,120,.17,12),yel,0,0,0,board);put(RB(5.6,.35,.6,.1),yel,0,-.24,.1,board);MB.led=rim.getSpacedPoints(39).map((p,i)=>{const m=flat('#fff');put(bit,m,p.x,p.y,.3,board,0).scale.setScalar(.075);return m});
  put(RB(6.6,8.7,.5,.5),std('#ff5f8a',.35),0,3.6,-.34,board);put(RB(6.2,1.5,.5,.35),std('#7d57cf',.35),0,-1.15,0,board);put(box(.07,5.25,.24),wh,MB.w+.035,2.6,.12,board);
  for(const[x,y]of MB.pin){const p=put(cyl(.045,.045,.3,10),chrome,x,y,.15,board);p.rotation.x=Math.PI/2}
  for(let i=1;i<9;i++){put(box(.05,.7,.24),yel,MB.x0+i*MB.sw,.35,.12,board);const k=put(cyl(.05,.05,.26,10),pink,MB.x0+i*MB.sw,.72,.13,board);k.rotation.x=Math.PI/2}
  MB.sl=[...Array(9)].map((_,i)=>{const m=flat('#5b4a90');put(new THREE.PlaneGeometry(MB.sw-.08,.72),m,slotX(i),.36,.02,board,0);const t=put(new THREE.PlaneGeometry(.34,.34),flat('#fff',{map:label(i+1,64,64,'#fff'),transparent:true}),slotX(i),.3,.03,board,0);const g=put(cone,flat('#fff',{transparent:true,opacity:0,depthWrite:false}),slotX(i),1.15,.08,board,0);g.scale.set(.25,.9,.02);return{m,g,k:0}});
  MB.bm=BUMP.map(([x,y,r],i)=>{const g=new THREE.Group();g.position.set(x,y,.14);board.add(g);const b=put(cyl(r,r*1.2,.28,30),std(['#ff5f7f','#4fb8ec','#ffc935'][i],.25),0,0,0,g);b.rotation.x=Math.PI/2;const m=flat('#fff');put(new THREE.TorusGeometry(r*.78,.045,8,30),m,0,0,.15,g,0);put(new THREE.PlaneGeometry(r*1.3,r*.7),flat('#fff',{map:label('10',96,52,'#fff'),transparent:true}),0,0,.16,g,0);return{g,m,k:0}});
  MB.ml=MILL.map(([x,y])=>{const g=new THREE.Group();g.position.set(x,y,.15);board.add(g);for(let i=0;i<4;i++){const a=put(RB(.52,.1,.2,.04,.02),std(['#ff6b8a','#ffd34d','#5ec5e8','#8fd98a'][i],.35),Math.cos(i*Math.PI/2)*.28,Math.sin(i*Math.PI/2)*.28,0,g);a.rotation.z=i*Math.PI/2}put(bit,yel,0,0,.08,g).scale.setScalar(.11);return g});
  for(const t of SLING){const s=new THREE.Shape();s.moveTo(...t[0]);s.lineTo(...t[1]);s.lineTo(...t[2]);s.lineTo(...t[0]);const m=std('#3fd18a',.3,{emissive:'#3fd18a',emissiveIntensity:0});put(new THREE.ExtrudeGeometry(s,{depth:.24,bevelEnabled:false}),m,0,0,0,board);hitL.push({m,k:0})}
  MB.st=STARS.map(([x,y])=>{const s=new THREE.Shape();for(let k=0;k<10;k++){const q=k%2?.075:.17,a=k/10*TAU;s[k?'lineTo':'moveTo'](Math.sin(a)*q,Math.cos(a)*q)}const m=flat('#ffe27a'),o=put(new THREE.ShapeGeometry(s),m,x,y,.05,board,0);return{o,m,on:1}});
  const hol=(x,y,c)=>{put(new THREE.CircleGeometry(.23,30),flat('#1c1238'),x,y,.03,board,0);const t=put(new THREE.TorusGeometry(.25,.055,10,32),std(c,.3),x,y,.05,board);return t};MB.h1=hol(MB.HOLE[0],MB.HOLE[1],'#ff8fc0');MB.h2=hol(MB.OUT[0],MB.OUT[1],'#8fe0ff');
  MB.vx=new THREE.Group();MB.vx.position.set(MB.VX[0],MB.VX[1],.04);board.add(MB.vx);for(let k=0;k<3;k++)for(let i=0;i<9;i++){const a=k*TAU/3+i*.3,q=.1+i*.055;put(bit,flat('#bff0ff',{transparent:true,opacity:.35+i*.05}),Math.cos(a)*q,Math.sin(a)*q,0,MB.vx,0).scale.setScalar(.028+i*.004)}
  MB.pd=new THREE.Group();board.add(MB.pd);put(RB(.86,.13,.24,.06,.03),pink,0,0,.13,MB.pd);
  MB.rod=put(cyl(.07,.07,1.1,14),chrome,2.32,-.35,.14,board);MB.cap=put(cyl(.15,.15,.12,18),std('#f2476a',.3),2.32,.18,.14,board);MB.kn=put(bit,std('#f2476a',.25),2.32,-.98,.16,board);MB.kn.scale.setScalar(.19)}
const hatR=new THREE.Mesh(bit,plush);hatR.scale.setScalar(.62);hatR.position.set(0,7.7,.15);hatR.castShadow=true;board.add(hatR);const padR=new THREE.Mesh(bit,plush);padR.scale.setScalar(.2);padR.position.set(0,.02,.3);MB.pd.add(padR);
const ballM=std('#ffc935',.06,{envMapIntensity:1.4}),ballO=put(new THREE.SphereGeometry(MB.r,22,16),ballM,0,0,.14,board);const trail=[...Array(9)].map((_,i)=>{const m=put(bit,flat('#fff3b0',{transparent:true,opacity:.34-i*.035,depthWrite:false}),0,0,.12,board,0);m.scale.setScalar(MB.r*(.9-i*.07));return m}),tp=[];
function pinReady(){hatR.geometry=padR.geometry=BY['Thỏ hồng'].geo;const c=MB.art.image;c.getContext('2d').drawImage(BY['Thỏ hồng'].im,302,350,420,420);MB.art.needsUpdate=true}
let mg={st:'idle',lit:[],n:0,pts:0,t:0,b:null},pull=0,mT=0,mSh=0,pacc=0;
const rollN=()=>{const r=Math.random();return r<.4?4:r<.7?3:r<.9?2:1},pickLit=()=>{const n=rollN(),a=[0,1,2,3,4,5,6,7,8].sort(()=>Math.random()-.5);mg.n=n;mg.lit=a.slice(0,n)};
const bsay=t=>$('bm').textContent=t;
function mStart(){if(mg.st!=='idle')return;if(S.xu<5){bsay('Mỗi viên bi cần 5 xu. Gắp thú hoặc bán bớt thú để kiếm thêm nhé.');return}S.xu-=5;save();ui();pickLit();Object.assign(mg,{st:'roll',t:0,pts:0,hop:0,cm:0,b:{x:2.29,y:.36,vx:0,vy:0,lane:1,t:0}});ballM.color.set(BC[Math.random()*6|0]);MB.st.forEach(s=>s.on=1);bsay('Máy đang chọn ô sáng...');mUI()}
function mRe(){if(mg.st!=='aim'||S.xu<2)return;S.xu-=2;save();ui();pickLit();mg.st='roll';mg.t=.3;bsay('Đổi đèn, hên xui nha...');mUI()}
function mFire(p){if(mg.st!=='aim'||p<.06)return;const b=mg.b;b.vy=(10.5+p*2.9)*rnd(.993,1.007);b.y=.42;b.t=0;mg.st='fly';tp.length=0;beep(150,.2,'sawtooth',.08,60+p*600);mUI()}
function ptHit(b,x,y,r,e,kick=0){const dx=b.x-x,dy=b.y-y,m=MB.r+r,d=Math.hypot(dx,dy);if(d>=m||d<1e-6)return false;const nx=dx/d,ny=dy/d,v=b.vx*nx+b.vy*ny;b.x=x+nx*m;b.y=y+ny*m;if(v<0){b.vx-=(1+e)*v*nx;b.vy-=(1+e)*v*ny;if(kick){b.vx+=nx*kick;b.vy+=ny*kick}if(v<-1.2&&!kick)beep(1400+Math.random()*1100,.03,'sine',Math.min(.05,-v*.012));return true}}
const segHit=(b,ax_,ay,bx,by,e,k)=>{const dx=bx-ax_,dy=by-ay,t=clamp(((b.x-ax_)*dx+(b.y-ay)*dy)/(dx*dx+dy*dy),0,1);return ptHit(b,ax_+dx*t,ay+dy*t,0,e,k)};
const sc_=(n,x,y,c)=>{mg.cm++;const k=n*(mg.cm>=20?3:mg.cm>=10?2:1);mg.pts+=k;flo(board,'+'+k,x,y+.25,.5,c);$('bp').textContent='+'+VN(mg.pts)};
function mStep(h){mT+=h;const b=mg.b,px=-.21+Math.sin(mT*1.5)*1.25,pv=Math.cos(mT*1.5)*1.875;MB.px=px;
  if(mg.st==='roll'){mg.t+=h;if(mg.t>1.5){mg.st='aim';beep(1200,.15,'triangle',.14);bsay(`${mg.n} ô sáng: ${TIER[mg.n][1].toLowerCase()}. Kéo lò xo rồi thả!`);mUI()}return}
  if(mg.st==='end'){mg.t+=h;if(mg.t>1.1){mg.st='idle';mUI()}return}
  if(mg.st!=='fly')return;const cool=b.t>16?0:1;b.t+=h;b.vy-=MB.g*h;const sp=Math.hypot(b.vx,b.vy);if(sp>13){b.vx*=13/sp;b.vy*=13/sp}b.x+=b.vx*h;b.y+=b.vy*h;b.cd=Math.max(0,(b.cd||0)-h);
  if(b.lane){b.x=2.29;if(b.y<.36){b.y=.36;b.vx=b.vy=0;mg.st='aim';bsay('Hơi nhẹ tay, bi lăn về rồi. Bắn lại miễn phí!');mUI();return}if(b.y>MB.ay+.55){b.lane=0;b.vx=-.01}return}
  if(b.x<MB.x0+MB.r){b.x=MB.x0+MB.r;b.vx=Math.abs(b.vx)*.7}
  if(b.y>MB.ay){const d=Math.hypot(b.x,b.y-MB.ay),L=2.5-MB.r;if(d>L){const nx=b.x/d,ny=(b.y-MB.ay)/d,v=b.vx*nx+b.vy*ny;b.x=nx*L;b.y=MB.ay+ny*L;if(v>0){b.vx-=1.02*v*nx;b.vy-=1.02*v*ny}}}
  if(b.x<1.95)b.in=1;if(b.in){segHit(b,MB.w,5.2,2.62,5.85,.5);segHit(b,MB.w,0,MB.w,5.2,.6)}else if(b.x>2&&b.y<MB.ay+.5&&b.vy<0){b.lane=1;return}
  if(b.x<-2.1&&b.y>4.2&&!b.cd){b.vx=rnd(2.4,4.6);b.vy=rnd(-1,2.4);b.cd=.4;mSh=.6;beep(500,.1,'square',.05,900);sc_(5,b.x,b.y,'#fff')} // lò xo góc trái hất bi vào giữa
  for(const p of MB.pin)ptHit(b,p[0],p[1],p[2],.62);
  BUMP.forEach((p,i)=>{if(ptHit(b,p[0],p[1],p[2],.7,cool*3.4)){MB.bm[i].k=1;mSh=.8;beep(620+i*160,.09,'square',.07,1100);sc_(10,p[0],p[1],'#fff3b0')}});
  MILL.forEach(([mx,my,s],q)=>{const w=s*(2.6+Math.sin(mT*.7+q)*1.6);if(Math.hypot(b.x-mx,b.y-my)<.8)for(let i=0;i<4;i++){const a=MB.ma[q]+i*Math.PI/2;if(segHit(b,mx,my,mx+Math.cos(a)*.54,my+Math.sin(a)*.54,.45)){const d=Math.hypot(b.x-mx,b.y-my);b.vx+=-Math.sin(a)*d*w*1.5;b.vy+=Math.cos(a)*d*w*1.5;if(!b.cd){b.cd=.18;sc_(5,mx,my+.2,'#bff0ff')}}}});
  SLING.forEach((t,i)=>{for(const[q,r]of[[0,1],[1,2]])if(segHit(b,...t[q],...t[r],.6,cool*2.8)){hitL[i].k=1;mSh=.6;beep(330,.09,'square',.07,700);sc_(10,t[1][0]+(i?-.2:.2),t[1][1],'#a9ffd0')}});
  MB.st.forEach((s,i)=>{if(s.on&&Math.hypot(b.x-STARS[i][0],b.y-STARS[i][1])<.28){s.on=0;beep(1500,.2,'triangle',.12,2200);sc_(30,...STARS[i],'#ffe27a')}});
  {const dx=b.x-MB.VX[0],dy=b.y-MB.VX[1],d=Math.hypot(dx,dy);if(d<MB.VX[2]&&cool){b.vx+=(-dy*26-dx*9)*h;b.vy+=(dx*26-dy*9+6)*h}} // lốc xoáy
  if(mg.hop<2&&!b.cd&&Math.hypot(b.x-MB.HOLE[0],b.y-MB.HOLE[1])<.2){mg.hop++;b.x=MB.OUT[0];b.y=MB.OUT[1]-.1;b.vx=rnd(-3.5,3.5);b.vy=rnd(-1,1.5);b.cd=.5;tp.length=0;mSh=1;beep(300,.35,'sine',.16,1600);sc_(50,MB.OUT[0],MB.OUT[1]-.4,'#ff9fd0');bsay('Chui lỗ thỏ, quay lại từ đầu!')}
  if(segHit(b,px-.38,1.98,px+.38,1.98,.75,cool*1.2)){b.vx+=pv*.5;beep(420,.07,'triangle',.1,640);if(!b.cd){b.cd=.15;sc_(5,px,2,'#ffc0dc')}}
  if(b.y<.86)for(let i=1;i<9;i++){const x=MB.x0+i*MB.sw;ptHit(b,x,.72,.05,.72);segHit(b,x,0,x,.7,.4)}
  if(Math.hypot(b.vx,b.vy)<.14){b.sl=(b.sl||0)+h;if(b.sl>.35){b.vx=rnd(-2,2);b.vy=rnd(1,2.6);b.sl=0}}else b.sl=0;
  if(b.t>30){b.x=rnd(-1.6,1.4);b.y=1.0;b.vx=b.vy=0;b.t=10}
  if(b.y<.26)mLand()}
MB.ma=[0,.6];
function mLand(){const b=mg.b,i=clamp(Math.floor((b.x-MB.x0)/MB.sw),0,8);b.y=.2;mg.st='end';mg.t=0;MB.sl[i].k=1;const ok=mg.lit.includes(i);
  if(ok){const[k,t]=TIER[mg.n];S[k]++;addP(mg.pts);bsay(`Trúng ô ${i+1}! ${t}, thêm ${VN(mg.pts)} điểm.`);pop(BY['Vé vàng'].src,mg.n===1?'SIÊU TRÚNG!':'Trúng rồi!',t,mg.n<3,mg.n===1?4200:2800);tune(mg.n<3?[523,659,784,1047,784,1047,1319,1568]:[523,659,784,1047]);if(!calm)party(mg.n===1?160:90)}
  else{mg.pts+=20;addP(mg.pts);const d=Math.min(...mg.lit.map(l=>Math.abs(l-i)));bsay(`${d===1?'Trời ơi, sát bên luôn!':`Rơi ô ${i+1}, chưa trúng.`} Vẫn được ${VN(mg.pts)} điểm.`);tune([440,392])}save();ui();mUI()}
function mUI(){const a=mg.st,on=a==='roll'||a==='aim'||a==='fly';$('bg').hidden=a==='aim'||on;$('pl').hidden=!on;$('pl').disabled=a!=='aim';$('br').hidden=a!=='aim';$('br').disabled=S.xu<2;$('bp').textContent=on||a==='end'?'+'+VN(mg.pts):'';[4,3,2,1].forEach(n=>$('b'+n).className=(on||a==='end')&&mg.n===n&&a!=='roll'?'on':'');$('go5').hidden=!(S.ve+S.vx+S.vg+S.vk)||on;ptsUI()}
function drawPin(dt){if(kp){pull=Math.min(1,pull+dt*.9);pK()}
  // gần ô sáng thì quay chậm cho hồi hộp
  const b=mg.b,slow_=mg.st==='fly'&&b&&!b.lane&&b.y<1.15&&b.vy<0&&mg.lit.some(l=>Math.abs(slotX(l)-b.x)<MB.sw*1.3)?.38:1;pacc+=dt*slow_;MILL.forEach((m,q)=>MB.ma[q]+=m[2]*(2.6+Math.sin(mT*.7+q)*1.6)*dt*slow_);while(pacc>=1/300){pacc-=1/300;mStep(1/300)}
  MB.ml.forEach((g,q)=>g.rotation.z=MB.ma[q]);MB.vx.rotation.z+=dt*4.5;MB.pd.position.set(MB.px||0,1.98,0);MB.cap.position.y=.18-pull*.45;MB.rod.position.y=-.35-pull*.45;MB.kn.position.y=-.98-pull*.45;
  ballO.visible=!!b&&mg.st!=='idle';if(b){ballO.position.set(b.x,b.lane&&b.y<.42?.36-pull*.45:b.y,.15);if(mg.st==='fly'){tp.unshift([b.x,b.y]);if(tp.length>18)tp.pop()}}trail.forEach((m,i)=>{const p=mg.st==='fly'&&tp[i*2+1];m.visible=!!p;if(p)m.position.set(p[0],p[1],.12)});
  MB.bm.forEach(o=>{o.k=Math.max(0,o.k-dt*4);o.g.scale.setScalar(1+o.k*.22);o.m.color.set(o.k>.1?'#fff9c0':'#ffffff').multiplyScalar(o.k>.1?1:.75)});hitL.forEach(o=>{o.k=Math.max(0,o.k-dt*4);o.m.emissiveIntensity=o.k*1.5});MB.st.forEach((s,i)=>{s.m.color.set(s.on?'#ffe27a':'#6a55a8');s.o.rotation.z=s.on?Math.sin(clock*3+i)*.3:0});MB.h1.scale.setScalar(1+Math.sin(clock*5)*.07);MB.h2.scale.setScalar(1+Math.cos(clock*5)*.07);
  const rl=mg.st==='roll',sh=rl?Math.floor(mg.t*mg.t*0+mg.t*(16-mg.t*7)):0;MB.sl.forEach((s,i)=>{s.k=Math.max(0,s.k-dt*.7);const on=rl?((i*5+sh*4)%9)<mg.n:mg.st!=='idle'&&mg.lit.includes(i),c=TIER[mg.n]?.[2]||'#fff';s.m.color.set(on?c:s.k?'#a893e0':'#4d3d86');if(on&&!rl)s.m.color.multiplyScalar(.86+Math.sin(clock*7)*.14);s.g.material.color.set(c);s.g.material.opacity=on?.26+Math.sin(clock*7)*.09:0});if(rl&&sh!==MB.os){MB.os=sh;beep(700+((sh*3)%7)*70,.03,'square',.03)}
  const fast=mg.st==='fly'||mg.st==='end'?9:3;MB.led.forEach((m,i)=>{m.color.setHSL(((i*.05-clock*(fast*.06))%1+1)%1,1,(i+(clock*fast|0))%3?.42:.75)});mSh=Math.max(0,mSh-dt*4);board.position.x=calm?0:Math.sin(clock*90)*mSh*.035;hatR.rotation.z=Math.sin(clock*(mg.st==='fly'?9:2))*.12;hatR.position.y=7.7+(mg.st==='fly'?Math.abs(Math.sin(clock*9))*.14:0);floTick(dt)}
const PK=$('pl');let pd=null;
PK.onpointerdown=e=>{if(mg.st!=='aim')return;e.preventDefault();PK.setPointerCapture(e.pointerId);pd=e.clientY};PK.onpointermove=e=>{if(pd!=null){pull=clamp((e.clientY-pd)/85,0,1);pK()}};
const pK=()=>{$('pk').style.transform=`translateY(${pull*62}px)`;$('pp').style.height=pull*100+'%'},pUp=()=>{if(pd==null)return;pd=null;mFire(pull);pull=0;pK()};PK.onpointerup=pUp;PK.onpointercancel=PK.onlostpointercapture=()=>{pd=null;pull=0;pK()};PK.oncontextmenu=e=>e.preventDefault();
$('bg').onclick=e=>{mStart();if(e.detail)$('bg').blur()};$('br').onclick=e=>{mRe();if(e.detail)$('br').blur()};$('go5').onclick=()=>area(2);

/* ================= Tháp xu: bảng đinh, 8 lỗ mỗi lỗ một trò, bàn đẩy vật lý thật ================= */
const BV=[20,50,100,200,500,1000],BCL=['#8fd16a','#4fb8ec','#ffc935','#ff944d','#b67bef','#ff3f6c'];
const HOLES=[['Kho báu','Gom 3 sao ra bi 500','#7d57cf'],['Bi 50','Rớt ngay một bi 50 điểm','#2f9fe0'],['Thỏ nhảy','Thỏ nhảy lên bàn giậm cho xu đổ','#ff7fb0'],['Đẩy mạnh','Bàn đẩy vươn xa hơn 6 giây','#ff7a3d'],['Tháp xu','Mọc tháp 8 đồng xu','#e0a10a'],['Vòng quay','10% ra bi 1.000','#e8386b'],['Nhân đôi','Bi rớt kế tiếp được x2 điểm','#22b07d'],['Bi 100','Rớt ngay một bi 100 điểm','#f0b400']];
const W10=[1000,20,'5 đồng',100,20,50,200,20,'5 đồng',100];
const psh=mkScene('#fff','#ffd9a0',.8);backdrop(psh,'#7d8ff0','#8b9cf5','#5a68c9');psh.children.forEach(l=>{if(l.isDirectionalLight){l.shadow.camera.top=8;l.shadow.camera.updateProjectionMatrix()}});const NCO=230;
let PU=null,dropX=0,holdD=0,autoT=0,psav=0,pacc2=0,psT=0,pwin=0,pwT=0,queue=[],qT=0,heat=0,lock=0,jw=null,puS=0,x2=0,bun=null,wh=null,wq=0,shkV=0,lastD=-9,tkT=0;
const ballTex=(c,v,x,y,r)=>{const i=BV.indexOf(v);c.fillStyle=BCL[i];c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x,y,r*.7,0,TAU);c.fill();c.fillStyle='#4a1430';let z=r*.95;c.textAlign='center';c.textBaseline='middle';do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=2}while(c.measureText(v).width>r*1.25);c.fillText(v,x,y+r*.06)};
const starP=(c,x,y,r,f)=>{c.fillStyle=f;c.beginPath();for(let i=0;i<10;i++){const q=i%2?r*.45:r,a=i/10*TAU;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.fill()},coinP=(c,x,y,r)=>{c.fillStyle='#d99400';c.beginPath();c.ellipse(x,y+r*.18,r,r*.42,0,0,TAU);c.fill();c.fillStyle='#ffd54a';c.beginPath();c.ellipse(x,y,r,r*.42,0,0,TAU);c.fill()};
const wheelP=(c,x,y,r)=>{for(let i=0;i<8;i++){c.fillStyle=BCL[i%6];c.beginPath();c.moveTo(x,y);c.arc(x,y,r,i/8*TAU,(i+1)/8*TAU);c.fill()}c.strokeStyle='#fff';c.lineWidth=r*.16;c.beginPath();c.arc(x,y,r,0,TAU);c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(x,y,r*.25,0,TAU);c.fill()};
const holeP=(c,i)=>{const w=128,h=256;c.fillStyle=HOLES[i][2];c.fillRect(0,0,w,h);const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0006');g.addColorStop(.45,'#0000');g.addColorStop(1,'#fff3');c.fillStyle=g;c.fillRect(0,0,w,h);const y=128;
  if(i===0){c.fillStyle='#8a4a1c';c.beginPath();c.roundRect(20,y-6,88,58,10);c.fill();c.fillStyle='#b8692c';c.beginPath();c.roundRect(16,y-34,96,36,16);c.fill();c.fillStyle='#ffd54a';c.fillRect(54,y-34,20,86);starP(c,64,y-62,24,'#ffe27a')}
  if(i===1)ballTex(c,50,64,y,50);if(i===7)ballTex(c,100,64,y,52);
  if(i===2){const m=BY['Thỏ hồng']?.im;if(m)c.drawImage(m,4,y-66,120,120)}
  if(i===3){c.fillStyle='#fff';for(const o of[-34,14]){c.beginPath();c.moveTo(24,y+o-14);c.lineTo(64,y+o+26);c.lineTo(104,y+o-14);c.lineTo(104,y+o+12);c.lineTo(64,y+o+52);c.lineTo(24,y+o+12);c.fill()}}
  if(i===4)for(let k=0;k<6;k++)coinP(c,64+(k%2?5:-5),y+46-k*17,42);
  if(i===5)wheelP(c,64,y,48);
  if(i===6){c.fillStyle='#fff';c.font='800 84px "Baloo 2",system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('x2',64,y+4)}};
const TW={hole:[],led:[],bm:[]};
{const{PX,ZE,ZB,PT,CHZ,GZ}=PS,wh_=std('#fff7ea',.35),bl=std('#3b4fc4',.3),yel=std('#ffc52e',.3),ZF=ZE+.55,pink=std('#ff5f8a',.3);
  put(RB(PX*2+1,2.6,5.6,.25),bl,0,-1.56,ZF-2.95,psh);put(box(PX*2+.04,.1,3.6),std('#e6ecff',.16),0,-.05,ZE-1.8,psh);put(box(PX*2,.05,.06),chrome,0,.005,ZE-.03,psh);put(RB(PX*2+1,.3,.25,.1),yel,0,-.42,ZF,psh);
  const slope=put(box(PX*2,.04,.6),std('#5b6fe0',.25),0,-.32,ZE+.24,psh);slope.rotation.x=.5;
  for(const s of[-1,1]){put(box(.08,1.0,GZ+1.5),std('#8fd8ff',.1,{transparent:true,opacity:.28,depthWrite:false}),s*(PX+.06),.47,(GZ-1.5)/2,psh,0);put(RB(.34,2.1,.34,.1),yel,s*(PX+.4),.1,ZF-.2,psh);put(bit,pink,s*(PX+.4),1.25,ZF-.2,psh).scale.setScalar(.24);put(RB(.42,7.2,.5,.16),yel,s*(PX+.24),2.6,-1.75,psh);put(box(.5,.03,ZE-GZ+.05),std('#2a1a3a',.9),s*(PX+.3),-.28,(ZE+GZ)/2,psh);
    for(let i=0;i<13;i++){const m=flat('#fff');put(bit,m,s*(PX+.24),.95+i*.41,-1.46,psh,0).scale.setScalar(.075);TW.led.push(m)}}
  TW.art=tex(720,684,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#2b2a86');g.addColorStop(.55,'#7a56cf');g.addColorStop(1,'#ff9cc0');c.fillStyle=g;c.fillRect(0,0,w,h);for(let i=0;i<70;i++){c.fillStyle=i%3?'#fff3b0':'#bff0ff';c.beginPath();c.arc((i*173)%w,(i*97)%(h*.75),i%9?2.5:5.5,0,TAU);c.fill()}c.fillStyle='#ffe9a0';c.beginPath();c.arc(w/2,300,150,0,TAU);c.fill();c.fillStyle='#ffdc80';for(const[x,y,r]of[[300,250,24],[420,340,30],[370,220,14]]){c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}
    for(const[x,y,k]of[[90,430,1],[640,450,1.1],[230,520,.9],[500,540,1]]){c.fillStyle='#ffffffb0';for(const[a,b,r]of[[-46,8,30],[0,-8,42],[46,8,30]]){c.beginPath();c.arc(x+a*k,y+b*k,r*k,0,TAU);c.fill()}}c.fillStyle='#ffffff66';for(let i=0;i<8;i++){c.beginPath();c.arc(i*104,h+6,72,0,TAU);c.fill()}});
  put(new THREE.PlaneGeometry(PX*2,4.56),std('#fff',.6,{map:TW.art,envMapIntensity:.3}),0,3.99,ZB-.01,psh);
  const redP=std('#fff4d0',.2,{metalness:.35});for(const[x,y,r]of PEG){const big=r>.05,p=put(cyl(big?r:.055,big?r:.055,.2,16),big?pink:redP,x,y,CHZ-.02,psh);p.rotation.x=Math.PI/2}
  for(let i=1;i<8;i++){const x=-PX+i*SW;put(box(.045,1.25,.2),yel,x,1.09,CHZ-.02,psh);const k=put(cyl(.05,.05,.22,12),pink,x,PS.SY,CHZ-.02,psh);k.rotation.x=Math.PI/2}
  TW.hole=HOLES.map((o,i)=>{const t=tex(128,256,c=>holeP(c,i)),m=flat('#fff',{map:t});put(new THREE.PlaneGeometry(SW-.03,1.24),m,sX(i),1.09,ZB+.012,psh,0);const g=put(new THREE.PlaneGeometry(SW-.05,1.35),flat('#fff7c0',{transparent:true,opacity:0,depthWrite:false}),sX(i),1.1,CHZ+.13,psh,0);return{m,t,g,k:0}});
  put(RB(PX*2+.1,.16,.2,.06),wh_,0,.44,ZB-.1,psh);
  TW.st=[0,1,2].map(i=>{const s=new THREE.Shape();for(let k=0;k<10;k++){const q=k%2?.045:.1,a=k/10*TAU;s[k?'lineTo':'moveTo'](Math.sin(a)*q,Math.cos(a)*q)}const m=flat('#4a3390');put(new THREE.ShapeGeometry(s),m,sX(0)+(i-1)*.17,.62,CHZ+.12,psh,0);return m});
  TW.mill=PMILL.map(([x,y])=>{const g=new THREE.Group();g.position.set(x,y,CHZ);psh.add(g);for(let i=0;i<4;i++){const a=i*Math.PI/2,o=put(RB(.4,.1,.16,.04,.02),std(['#ff6b8a','#ffd34d','#5ec5e8','#8fd98a'][i],.35),Math.cos(a)*.21,Math.sin(a)*.21,0,g);o.rotation.z=a}put(bit,yel,0,0,.06,g).scale.setScalar(.1);return g});
  TW.bm=PBUMP.map(([x,y,r],i)=>{const g=new THREE.Group();g.position.set(x,y,CHZ-.03);psh.add(g);const col=['#ffc935','#ff5f9a','#4fb8ec','#3fd18a'][i],b=put(cyl(r,r,.2,30),std(col,.25),0,0,0,g);b.rotation.x=Math.PI/2;const m=flat('#fff');put(new THREE.TorusGeometry(r*.9,.035,8,30),m,0,0,.11,g,0);const f=new THREE.Mesh(bit,plush);f.scale.setScalar(.01);f.position.set(0,0,.12);g.add(f);return{g,m,f,k:0,r}});
  // bảng hiệu và vòng quay trên đỉnh
  put(RB(PX*2+1.1,.95,.5,.24),pink,0,6.72,-1.9,psh);for(const[t,x]of[['Tháp Xu',-1.9],['Trên Mây',1.9]]){const T=tex(400,150,()=>{}),d=()=>{const c=T.image.getContext('2d');c.clearRect(0,0,400,150);c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';let z=112;do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=3}while(c.measureText(t).width>380);c.fillText(t,200,83);T.needsUpdate=true};d();document.fonts?.ready.then(d);put(new THREE.PlaneGeometry(1.75,.66),flat('#fff',{map:T,transparent:true}),x,6.72,-1.63,psh,0)}
  const wg=TW.wg=new THREE.Group();wg.position.set(0,6.92,-1.5);psh.add(wg);const rim=put(cyl(1.02,1.02,.22,48),yel,0,0,-.03,wg);rim.rotation.x=Math.PI/2;TW.wt=tex(512,512,()=>{});const dw=()=>{const c=TW.wt.image.getContext('2d');W10.forEach((v,i)=>{const a=i/10*TAU-Math.PI/2;c.fillStyle=typeof v==='number'?BCL[BV.indexOf(v)]:'#fff';c.beginPath();c.moveTo(256,256);c.arc(256,256,256,a,a+TAU/10);c.fill();c.save();c.translate(256,256);c.rotate(a+TAU/20+Math.PI/2);c.fillStyle='#3a0f24';c.font=`800 ${v===1000?60:58}px "Baloo 2",system-ui,sans-serif`;c.textAlign='center';let q=60;while(c.measureText(v).width>124)c.font=`800 ${q-=3}px "Baloo 2",system-ui,sans-serif`;c.fillText(v,0,-176);c.restore()});TW.wt.needsUpdate=true};dw();document.fonts?.ready.then(dw);
  TW.disc=put(new THREE.CircleGeometry(.92,48),flat('#fff',{map:TW.wt}),0,0,.09,wg,0);put(bit,pink,0,0,.12,wg).scale.setScalar(.15);const pt=put(cone,wh_,0,1.0,.17,wg);pt.scale.set(.13,-.32,.1)}
const pblk=put(RB(PS.PX*2-.02,PS.PT,3.2,.05,.025),std('#ff9ec2',.25),0,PS.PT/2,-1.6,psh),pstr=put(box(PS.PX*2-.1,.06,.05),flat('#fff'),0,PS.PT/2,0,psh,0);
const dropper=new THREE.Group();psh.add(dropper);put(RB(.8,.36,.45,.1),std('#ffc52e',.3),0,PS.DY+.3,PS.CHZ+.05,dropper);put(cone,std('#f2476a',.3),0,PS.DY+.06,PS.CHZ+.05,dropper).scale.set(.15,-.28,.15);
const bunny=new THREE.Mesh(bit,plush);bunny.castShadow=true;bunny.visible=false;bunny.scale.setScalar(.55);psh.add(bunny);
const cface=tex(128,128,c=>{c.fillStyle='#ffcb45';c.fillRect(0,0,128,128);c.strokeStyle='#d99400';c.lineWidth=9;c.beginPath();c.arc(64,64,52,0,TAU);c.stroke();starP(c,64,64,33,'#e8a71c')});
const cinst=new THREE.InstancedMesh(cyl(PS.CR,PS.CR,PS.CH,28),[std('#e09a14',.25,{metalness:.45}),std('#fff',.28,{map:cface,metalness:.15}),std('#fff',.28,{map:cface,metalness:.15})],NCO+60);cinst.castShadow=cinst.receiveShadow=true;cinst.frustumCulled=false;cinst.count=0;psh.add(cinst);
const bmat=BV.map((v,i)=>std('#fff',.12,{envMapIntensity:.9,map:tex(256,128,c=>{c.fillStyle=BCL[i];c.fillRect(0,0,256,128);for(const x of[64,192]){c.fillStyle='#fff';c.beginPath();c.ellipse(x,64,40,38,0,0,TAU);c.fill();c.fillStyle='#4a1430';let z=48;c.textAlign='center';c.textBaseline='middle';do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=2}while(c.measureText(v).width>68);c.fillText(v,x,67)}})})),bgeo=BR.map(r=>new THREE.SphereGeometry(r,28,20));
const RAPURL='https://cdn.jsdelivr.net/npm/@dimforge/rapier3d-simd-compat@0.21.0/dist/rapier.mjs';
const psay=t=>$('pm').textContent=t,PHI='8 lỗ, lỗ nào cũng có trò vui. Kéo trên máy để chọn chỗ thả, còn lại là hên xui!';
function towReady(){const g=n=>BY[n]?.geo||BY['Thỏ hồng'].geo;['Gấu nâu','Thỏ hồng','Ếch xanh','Gấu nâu'].forEach((n,i)=>{const o=TW.bm[i];o.f.geometry=g(n);o.f.scale.setScalar(o.r*1.05)});bunny.geometry=g('Thỏ hồng');const t=TW.hole[2].t;holeP(t.image.getContext('2d'),2);TW.hole.forEach((h,i)=>{holeP(h.t.image.getContext('2d'),i);h.t.needsUpdate=true})}
async function puLoad(){if(PU||puS===1)return;puS=1;psay('Đang lắp máy đẩy xu, đợi xíu nha...');towReady();try{const R=await loadR();const p=new Push(R);p.fill();for(let i=0;i<1500;i++){p.step();if(i%70===69)await new Promise(r=>setTimeout(r))}rBall(p,-.9,1,.7,0);rBall(p,.9,1,.7,1);for(let i=0;i<40;i++)p.step();p.ev=[];PU=p;puS=2;psay(PHI)}catch(e){puS=0;psay('Không nạp được máy đẩy xu. Kiểm tra mạng rồi vào lại nhé. iPhone cần iOS 16.4 trở lên.')}pUI()}
function rBall(p,x,y,z,v){const c=p.ball(x,y,z,v);c.m=new THREE.Mesh(bgeo[v],bmat[v]);c.m.castShadow=true;psh.add(c.m);return c}
const giveB=(v,x,y=1.0,z=-1.0)=>queue.push(['b',BV.indexOf(v),x,y,z]),pMany=()=>PU.l.filter(c=>c.k<0).length;
function pDrop(){if(!PU||jw)return;if(PU.t-lastD<.16)return;if(lock>0){psay(`Máy đang khoá vì bị rung mạnh, chờ ${Math.ceil(lock)} giây.`);return}if(pMany()>NCO){psay('Bàn đầy xu rồi, chờ nó rớt bớt đã!');return}if(S.xu<5){psay('Mỗi lần thả cần 5 xu. Ra máy gắp thú nhận xu miễn phí hoặc bán bớt thú nhé.');return}lastD=PU.t;S.xu-=5;psav=1;PU.drop(clamp(dropX+rnd(-.08,.08),-2.1,2.1));beep(1000,.04,'square',.02,1500);ui()}
function pShake(){if(!PU||lock>0||jw)return;PU.shake(Math.random());heat+=1;shkV=1;beep(80,.25,'sawtooth',.1,40);if(heat>2.6){lock=8;heat=0;holdD=0;psay('Tít tít! Cảm biến rung phát hiện rồi, máy khoá 8 giây.');[880,660,880,660].forEach((f,i)=>beep(f,.15,'square',.05,f,i*.16))}else psay(heat>1.6?'Cẩn thận! Lắc thêm là máy khoá đó.':'Rầm! Xu nhúc nhích rồi.')}
/* xu lọt lỗ nào thì trò lỗ đó chạy */
function holeGo(i){const x=sX(i),h=HOLES[i];TW.hole[i].k=1;let t=h[0]+'! '+h[1]+'.';flo(psh,i===6?'x2':h[0],x,1.9,-1.2,'#fff',1.7);beep([523,587,659,698,784,880,988,1047][i],.16,'triangle',.12,1400);
  if(i===0){S.gm=(S.gm+1)%3;if(!S.gm){giveB(500,x);t='Mở kho báu! Bi 500 đang rớt xuống!';tune([523,659,784,1047,1319]);if(!calm)party(60)}else t=`Kho báu có ${S.gm}/3 sao rồi.`}
  if(i===1)giveB(50,x);if(i===7)giveB(100,x);
  if(i===2){if(bun)bun.n+=2;else bun={x,t:0,n:3,i:0}}
  if(i===3){PU.pw=Math.min(12,Math.max(0,PU.pw)+6);beep(90,.5,'sawtooth',.1,260)}
  if(i===4)queue.push(['t',clamp(x,-1.6,1.6)]);
  if(i===5){if(wq<8)wq++;else giveB(20,x)}
  if(i===6){x2=Math.min(9,x2+1);xUI()}
  psay(t)}
const xUI=()=>$('px2').textContent=x2?`Bi kế tiếp x2${x2>1?` (còn ${x2})`:''}`:'';
function wEnd(){const v=W10[wh.i];if(typeof v==='number'){giveB(v,rnd(-.6,.6),2.6,.6);psay(v===1000?'BI 1.000 ĐIỂM!!! Canh cho nó rớt nha!':`Vòng quay ra bi ${v}.`)}else{for(let k=0;k<5;k++)queue.push(['c',rnd(-1.6,1.6),rnd(.7,1.4)]);psay('Vòng quay ra 5 đồng xu, rớt xuống bàn luôn!')}flo(psh,typeof v==='number'?VN(v):v,0,5.6,-1,'#fff3b0',2.4);if(v===1000){tune([523,659,784,1047,1319,1568]);if(!calm)party(110)}else tune([659,880]);wh=null}
function pOut(c){if(c.k<0){if(c.g!==1)return;pwin+=2;S.xu+=2;pwT=1.5;beep(1300+Math.min(14,pwin/2)*75,.06,'triangle',.07);$('pw').textContent='+'+pwin+' xu';if(pwin===20)psay('Đổ rồi, đổ rồi! 20 xu một lượt!')}
  else{const d=x2>0,v=BV[c.k]*(d?2:1),nw=!(S.bs>>c.k&1);if(d){x2--;xUI()}addP(v);S.bs|=1<<c.k;const p=c.b.translation();flo(psh,'+'+VN(v),clamp(p.x,-1.9,1.9),.7,2.3,d?'#8dffb8':'#fff3b0',2);psay(`Bi ${VN(BV[c.k])}${d?' được x2, thành '+VN(v):''} điểm!${nw?' Thắp thêm một đèn.':''}`);tune(v>=500?[659,784,1047,1319]:[659,880]);if(v>=500&&!calm)party(60);if(S.bs===63){S.bs=0;jStart()}}
  psav=1;ui();pUI()}
/* vòng quay lớn khi đủ 6 loại bi: 5 ô bằng nhau, mỗi ô đúng 20% */
const JP=['JACKPOT','Mưa 40 đồng xu','5 bi điểm','1.000 điểm','Tháp 36 đồng xu'];
function jStart(){jw={i:Math.random()*5|0,t:0};holdD=0;$('jw').hidden=false;$('jt').textContent='Đủ 6 loại bi! 20% trúng Jackpot 10.000 điểm';const d=$('jd');d.style.transition='none';d.style.transform='rotate(0deg)';d.getBoundingClientRect();d.style.transition=calm?'none':'transform 4.6s cubic-bezier(.12,.7,.12,1)';d.style.transform=`rotate(${360*7-(jw.i*72+36+rnd(-26,26))}deg)`;tune([523,659,784,1047])}
function jEnd(){const i=jw.i;if(i===0){addP(10000);$('jt').textContent='JACKPOT! 10.000 ĐIỂM!!!';tune([523,659,784,1047,1319,1568,2093]);if(!calm)party(160)}else{$('jt').textContent='Trúng '+JP[i]+'!';tune([523,659,784,1047]);if(!calm)party(70);if(i===1)for(let k=0;k<40;k++)queue.push(['c',rnd(-1.8,1.8),rnd(.75,1.5)]);if(i===2)[50,100,100,200,500].forEach((v,k)=>giveB(v,-1.6+k*.8));if(i===3)addP(1000);if(i===4)queue.push(['T'])}save();ui();pUI()}
function pTower(x=0,z=1.0,n=9,w=4){for(let l=0;l<n;l++)for(const[a,b]of w===4?[[-1,-1],[1,-1],[-1,1],[1,1]]:[[0,0]])PU.coin(x+a*.24,.62+l*(PS.CH+.004),z+b*.24)}
function pUI(){$('pls').innerHTML=BV.map((v,i)=>`<u class="${S.bs>>i&1?'on':''}" style="--c:${BCL[i]}">${v===1000?'1K':v}</u>`).join('');$('pb').disabled=!PU;$('ps').disabled=!PU;xUI();ptsUI()}
function pTick(){for(const c of PU.step())pOut(c);for(const c of PU.dead||[])if(c.m)psh.remove(c.m);PU.dead=[];
  for(const e of PU.ev){if(e[0]==='s')holeGo(e[1]);else if(e[0]==='b'){TW.bm[e[1]].k=1;beep(560+e[1]*130,.08,'square',.05,1000)}else if(clock-tkT>.05||clock<tkT){tkT=clock;beep(1700+Math.random()*900,.025,'sine',.03)}}PU.ev.length=0;
  qT-=1/60;if(queue.length&&qT<=0){const q=queue.shift();if(q[0]==='b'){if(PU.l.filter(c=>c.k>=0).length<22){rBall(PU,q[2],q[3],q[4],q[1]);qT=.12}else{queue.push(q);qT=.1}}else if(q[0]==='c'){PU.coin(q[1],2.6,q[2]);qT=.05}else if(q[0]==='t'){pTower(q[1],1.15,8,1);qT=.1}else{pTower();qT=1}}
  if(!wh&&wq>0){wq--;const i=Math.random()*10|0;wh={i,t:0,a0:TW.disc.rotation.z%TAU,a1:0};wh.a1=TAU*4+(i+.5)*TAU/10+rnd(-.22,.22);beep(500,.3,'triangle',.08,1200)}
  if(wh){wh.t+=1/60;const T=wq?1.3:2.1,u=Math.min(1,wh.t/T),e=1-Math.pow(1-u,3),o=TW.disc.rotation.z;TW.disc.rotation.z=wh.a0+(wh.a1-wh.a0)*e;if(Math.floor(o/TAU*10)!==Math.floor(TW.disc.rotation.z/TAU*10))beep(1500,.02,'square',.02);if(u>=1)wEnd()}
  if(bun){bun.t+=1/60/.5;if(bun.t>=1){bun.t=0;bun.i++;const z=[1.0,1.35,.9][bun.i%3];PU.thump(bun.nx??bun.x,z,1.15,1);shkV=.7;beep(140,.18,'sawtooth',.1,60);bun.x=bun.nx??bun.x;bun.nx=clamp(rnd(-1.8,1.8),-1.8,1.8);if(bun.i>=bun.n){bun.n=0;bun=null}}}}
function drawPush(dt){floTick(dt);if(!PU)return;pacc2=Math.min(pacc2+dt,.06);while(pacc2>=1/60){pacc2-=1/60;pTick()}
  if(jw){jw.t+=dt;if(jw.t>(calm?.6:4.8)&&!jw.d){jw.d=1;jEnd()}if(jw.t>(calm?2.6:7.2)){jw=null;$('jw').hidden=true}}
  heat=Math.max(0,heat-dt*.28);if(lock>0){lock-=dt;if(lock<=0)psay('Máy mở khoá rồi, chơi tiếp thôi.')}
  if(holdD){autoT-=dt;if(autoT<=0){autoT=.4;pDrop()}}const kx=(keys.r|0)-(keys.l|0);if(kx)dropX=clamp(dropX+kx*dt*2.6,-2.05,2.05);
  if(pwT>0){pwT-=dt;if(pwT<=0){if(pwin>11)psay(`Vừa đổ ${pwin} xu một lượt!`);pwin=0;$('pw').textContent=''}}psT+=dt;if(psav&&psT>1){psT=0;psav=0;save()}
  dropper.position.x=dropX;const z=PU.p.translation().z;pblk.position.z=z;pstr.position.z=z+1.6;pstr.material.color.set(PU.pw>0&&Math.sin(clock*18)>0?'#ff7a3d':'#ffffff');shkV=Math.max(0,shkV-dt*3);psh.position.x=calm?0:Math.sin(clock*80)*shkV*.05;
  TW.mill.forEach((g,i)=>g.rotation.z=PU.ma[i]);TW.bm.forEach((o,i)=>{o.k=Math.max(0,o.k-dt*4);o.g.scale.setScalar(1+o.k*.25);o.m.color.set(o.k>.1?'#fff9a0':'#ffffff');o.f.rotation.z=Math.sin(clock*2+i)*.14});TW.st.forEach((m,i)=>m.color.set(i<S.gm?'#ffe27a':'#4a3390'));
  TW.hole.forEach((o,i)=>{o.k=Math.max(0,o.k-dt*1.6);o.g.material.opacity=o.k*.75;const b=.86+Math.sin(clock*3-i*.8)*.14;o.m.color.setRGB(b,b,b)});TW.led.forEach((m,i)=>m.color.setHSL(((i%13)*.07-clock*(PU.pw>0||wh?1.2:.25)%1+2)%1,1,(i+(clock*5|0))%3?.5:.8));
  bunny.visible=!!bun;if(bun){const a=bun.x,b=bun.nx??bun.x;bunny.position.set(a+(b-a)*bun.t,.55+Math.sin(bun.t*Math.PI)*1.5,1.1);const q=bun.t<.15?1-(.15-bun.t)*2:1;bunny.scale.set(.55/Math.sqrt(q),.55*q,.55/Math.sqrt(q))}
  let n=0;for(const c of PU.l){const p=c.b.translation(),q=c.b.rotation();if(c.m){c.m.position.copy(p);c.m.quaternion.copy(q);continue}Eq.set(q.x,q.y,q.z,q.w);cinst.setMatrixAt(n++,M_.compose(Ep.set(p.x,p.y,p.z),Eq,Es));if(n>=NCO+60)break}cinst.count=n;cinst.instanceMatrix.needsUpdate=true}
const M_=new THREE.Matrix4(),Eq=new THREE.Quaternion(),Es=new V3(1,1,1),Ep=new V3();
const PB=$('pb');PB.onpointerdown=e=>{e.preventDefault();PB.setPointerCapture(e.pointerId);holdD=1;autoT=.45;pDrop()};PB.onpointerup=PB.onpointercancel=PB.onlostpointercapture=()=>{holdD=0};PB.onclick=e=>{if(!e.detail)pDrop()};PB.oncontextmenu=e=>e.preventDefault();$('ps').onclick=e=>{pShake();if(e.detail)$('ps').blur()};
const pAim=e=>{rc.setFromCamera(ndc(e),camera);pl.setFromNormalAndCoplanarPoint(vA.set(0,0,1),vB.set(0,0,PS.CHZ));if(rc.ray.intersectPlane(pl,vC))dropX=clamp(vC.x,-2.05,2.05)};
function camGame(top,t){if(tab===5){const bot=$('mp').offsetHeight,ah=Math.max(150,H-top-bot),d=Math.max(8.9/(2*t)*H/ah,6.3/(2*t*camera.aspect))+1;camera.position.set(0,3.4,d);camera.lookAt(0,3.2,0);camera.setViewOffset(W,H,0,(bot-top)/2,W,H)}
  else{const bot=$('pu').offsetHeight,ah=Math.max(150,H-top-bot),d=Math.max(9.1/(2*t)*H/ah,5.9/(2*t*camera.aspect))+1.4,e=.34;camera.position.set(0,3.25+Math.sin(e)*d,Math.cos(e)*d);camera.lookAt(0,3.25,-.3);camera.setViewOffset(W,H,0,(bot-top)/2,W,H)}}

/* ---------- vật lý máy gắp blind box (Rapier): hộp cứng, càng 4 ngón có sức kẹp hữu hạn ---------- */
const CX=2.05,CZ_=1.35,CR0={x0:-2.05,x1:-1.0,z0:.27,z1:1.35,h:.8},CTOP=2.95,CHOME=[-1.52,.81],CLX=1.63,CLZ=.92;
const FP=[[.13,0],[.54,-.12],[.54,-.84],[.37,-1.1]],CK={T:3.4,car:.82,dam:.25,op:.05,cl:-.62,mu:1,fm:.32,rot:Math.PI/4,F:60,bf:.5,sc:1,ctr:.6,wg:40,wt:50};
const BXS={box:[.52,.64,.46],gable:[.5,.68,.46],drum:[.28,.6],hex:[.3,.6],tent:[.52,.7,.48]};
class Crane{
  constructor(R){this.R=R;const w=this.w=new R.World({x:0,y:-14,z:0});w.timestep=1/120;w.numSolverIterations=10;this.l=[];this.c={x:CHOME[0],z:CHOME[1],vx:0,vz:0,st:'idle',t:0,yt:CTOP,grip:1,had:null,rc:0};
    const fix=(hx,hy,hz,x,y,z,f=.5,g=0xffffffff)=>w.createCollider(R.ColliderDesc.cuboid(hx,hy,hz).setTranslation(x,y,z).setFriction(f).setCollisionGroups(g)),q=CR0;
    fix((CX-q.x1)/2,.3,CZ_,(CX+q.x1)/2,-.3,0);fix((q.x1-q.x0)/2+.02,.3,(q.z0+CZ_)/2,(q.x0+q.x1)/2,-.3,(q.z0-CZ_)/2); // sàn chừa máng
    fix(.03,(q.h+.6)/2,(q.z1-q.z0)/2,q.x1,(q.h-.6)/2,(q.z0+q.z1)/2,.1);fix((q.x1-q.x0)/2,(q.h+.6)/2,.03,(q.x0+q.x1)/2,(q.h-.6)/2,q.z0,.1);
    for(const s of[-1,1]){fix(.2,4,2,s*(CX+.2),2,0,.1,0x00040001);fix(3,4,.2,0,2,s*(CZ_+.2),.1,0x00040001)}
    const h=this.hub=w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(CHOME[0],CTOP,CHOME[1]).lockRotations().setGravityScale(0).setCanSleep(false).setCcdEnabled(true));
    w.createCollider(R.ColliderDesc.cylinder(.1,.17).setTranslation(0,.02,0).setDensity(300).setFriction(.3),h);
    this.f=[0,1,2,3].map(i=>{const a=CK.rot+i*Math.PI/2,ca=Math.cos(a),sa=Math.sin(a),b=w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(CHOME[0]+ca*.13,CTOP,CHOME[1]+sa*.13).setGravityScale(0).setCanSleep(false).setCcdEnabled(true));
      for(let k=0;k<3;k++){const[p,q]=[FP[k],FP[k+1]],r0=p[0]-.13,r1=q[0]-.13,L=Math.hypot(r1-r0,q[1]-p[1]),m=(r0+r1)/2,an=Math.atan2(r1-r0,q[1]-p[1]); // capsule dọc trục y xoay trong mặt phẳng đứng
        const ax={x:sa,y:0,z:-ca},s=Math.sin(an/2),c=Math.cos(an/2);w.createCollider(R.ColliderDesc.capsule(L/2,.036).setTranslation(ca*m,(p[1]+q[1])/2,sa*m).setRotation({x:ax.x*s,y:0,z:ax.z*s,w:c}).setDensity(50).setFriction(CK.mu).setFrictionCombineRule(R.CoefficientCombineRule.Max).setCollisionGroups(0x00020008),b)}
      const j=w.createImpulseJoint(R.JointData.revolute({x:ca*.13,y:0,z:sa*.13},{x:0,y:0,z:0},{x:-sa,y:0,z:ca}),h,b,true);j.setLimits(CK.cl,CK.op);j.setContactsEnabled(false);return{b,a,ca,sa,j,th:0}});
    }
  // góc mở của ngón: dương là banh ra
  ang(f){const q=f.b.rotation();return 2*Math.atan2(q.z*f.ca-q.x*f.sa,q.w)}
  add(sh,x,y,z,m=1,tilt=0){const R=this.R,d=BXS[sh].map(v=>v*CK.sc),b=this.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(x,y,z).setLinearDamping(.15).setAngularDamping(.6).setCcdEnabled(true));const a=(Math.random()-.5)*(Math.random()<.5?.5:3);if(tilt){const q=[0,0,0,0].map(()=>Math.random()-.5),n=Math.hypot(...q)||1;b.setRotation({x:q[0]/n,y:q[1]/n,z:q[2]/n,w:q[3]/n},true)}else b.setRotation({x:0,y:Math.sin(a/2),z:0,w:Math.cos(a/2)},true);let c;
    if(sh==='drum')c=R.ColliderDesc.cylinder(d[1]/2,d[0]);else if(sh==='hex'){const p=[];for(let i=0;i<6;i++){const a=(i+.5)/6*Math.PI*2;for(const s of[-1,1])p.push(Math.sin(a)*d[0],s*d[1]/2,Math.cos(a)*d[0])}c=R.ColliderDesc.convexHull(new Float32Array(p))}
    else if(sh==='box')c=R.ColliderDesc.cuboid(d[0]/2,d[1]/2,d[2]/2);else{const X=d[0]/2,Y=d[1]/2,Z=d[2]/2,e=Y-.17,p=[];for(const s of[-1,1])for(const t of[-1,1])p.push(s*X,-Y,t*Z,s*X,e,t*Z);if(sh==='tent')p.push(0,Y,0);else p.push(-X,Y,0,X,Y,0);c=R.ColliderDesc.convexHull(new Float32Array(p))}
    const cl=this.w.createCollider(c.setFriction(CK.bf).setRestitution(.08).setMass(m).setCollisionGroups(0x0001ffff),b);const o={b,cl,sh,m,k:0};this.l.push(o);return o}
  held(){const h=this.hub.translation();return h.y<1.6?null:this.l.find(o=>{const p=o.b.translation();return Math.hypot(p.x-h.x,p.z-h.z)<.6&&p.y<h.y&&h.y-p.y<1.4&&p.y>1})||null}
  go(grip){const c=this.c;if(c.st!=='idle')return false;c.grip=grip;c.had=null;c.rc=0;const h=this.hub.translation();let bt=null,bv=-9;for(const o of this.l){const p=o.b.translation(),d=Math.hypot(p.x-h.x,p.z-h.z),v=p.y-d*1.2;if(d<.5&&v>bv){bv=v;bt=o}}this.aim(bt);this.to('drop');return true}
  aim(t){if(this.tg&&!this.tg.x)this.tg.cl.setCollisionGroups(0x0001ffff);this.tg=t;t?.cl.setCollisionGroups(0x0009ffff)} // ngón chỉ chạm hộp đang nhắm
  to(s){if(s==='idle')this.aim(null);this.c.st=s;this.c.t=0;this.on?.(s)}
  step(jx=0,jz=0){const h=1/120,c=this.c,H=this.hub,m=H.mass();c.t+=h;let wx=0,wz=0,acc=9;
    if(c.st==='idle'){wx=jx*1.9;wz=jz*1.9;acc=14}else if(c.st==='carry'){const dx=CHOME[0]-c.x,dz=CHOME[1]-c.z,d=Math.hypot(dx,dz)||1,v=1.25*Math.min(1,Math.max(.1,d/.35));wx=dx/d*v;wz=dz/d*v}
    const A=acc*h,cl=(v,a)=>Math.max(-a,Math.min(a,v));c.vx+=cl(wx-c.vx,A);c.vz+=cl(wz-c.vz,A);c.x+=c.vx*h;c.z+=c.vz*h;if(Math.abs(c.x)>CLX){c.x=Math.sign(c.x)*CLX;c.vx*=-.15}if(Math.abs(c.z)>CLZ){c.z=Math.sign(c.z)*CLZ;c.vz*=-.15}
    const p=H.translation(),v=H.linvel();let vy=(CTOP-p.y)*6;if(c.st==='drop')vy=-1.7;else if(c.st==='close')vy=c.t<.55&&p.y>1.17?-1.1:0;else if(c.st==='lift')vy=1.15*Math.min(1,c.t*2.5);
    // dây treo: kéo ngang như con lắc, kéo dọc có lực giới hạn nên càng đè lên hộp thì dừng
    if((c.st==='drop'&&c.rc>0||c.st==='close'&&c.t<.4)&&CK.wg){const w=CK.wg*m*h;H.applyImpulse({x:Math.cos(c.t*38)*w,y:0,z:Math.sin(c.t*38)*w},true)}
    let ox=0,oz=0;if(this.tg&&(c.st==='drop'||c.st==='close')){const q=this.tg.b.translation();ox=(q.x-c.x)*CK.ctr;oz=(q.z-c.z)*CK.ctr} // dây chùng nên càng tự trôi vào giữa hộp
    const L=Math.max(.6,CTOP+.85-p.y),k=26/L,M=m+.6;H.applyImpulse({x:(k*(c.x+ox-p.x)*1.6-v.x*1.7+c.vx*1.2)*M*h*2,y:cl((vy-v.y)*M*22,c.st==='drop'||c.st==='close'?CK.F:220)*h,z:(k*(c.z+oz-p.z)*1.6-v.z*1.7+c.vz*1.2)*M*h*2},true);
    const shut=c.st==='close'||c.st==='lift'||c.st==='carry'||c.st==='wait',T=CK.T*c.grip*(c.st==='carry'||c.st==='wait'?CK.car:1);
    for(const f of this.f){f.th=this.ang(f);const w=f.b.angvel(),o=w.z*f.ca-w.x*f.sa,q=(shut?-T:cl((CK.op-f.th)*3,.8))-o*CK.dam;f.b.applyTorqueImpulse({x:-f.sa*q*h,y:0,z:f.ca*q*h},true)}
    this.w.step();
    if(c.st==='drop'){const s=H.linvel().y>-.35&&c.t>.25;c.rc=s?c.rc+1:0;if(c.rc>CK.wt||p.y<1.17)this.to('close')}
    else if(c.st==='close'){if(c.t>.95)this.to('lift')}
    else if(c.st==='lift'){if(p.y>=CTOP-.05){c.had=this.held();this.to('carry')}else if(c.t>6)this.to('open')}
    else if(c.st==='carry'){if(c.had&&this.held()!==c.had){c.had=null;this.on?.('slip')}if(Math.hypot(c.x-CHOME[0],c.z-CHOME[1])<.02){c.vx=c.vz=0;this.to('wait')}}
    else if(c.st==='wait'){if(c.t>.7)this.to('open')}else if(c.st==='open'&&c.t>1.6)this.to('idle');
    const out=[];for(const o of this.l){const q=o.b.translation();if(q.y<-.75){o.x=1;if(this.tg===o)this.tg=null;out.push(o)}
      else if(q.x<CR0.x1+.12&&q.z>CR0.z0-.12&&q.y>.6&&q.y<1.6){const u=o.b.linvel();if(Math.hypot(u.x,u.y,u.z)<.12){if(++o.k>90)o.b.applyImpulse({x:(CHOME[0]-q.x)*.3*o.m,y:0,z:(CHOME[1]-q.z)*.3*o.m},true)}else o.k=0}}
    if(out.length){this.l=this.l.filter(o=>!o.x);for(const o of out)this.w.removeRigidBody(o.b)}return out}
  shake(){const a=Math.random()*6.28,x=Math.cos(a),z=Math.sin(a);for(const o of this.l){const m=o.m;o.b.applyImpulse({x:(x*1.5+Math.random()-.5)*m,y:(1+Math.random()*1.3)*m,z:(z*1.5+Math.random()-.5)*m},true)}}
}
/* ================= Vỏ hộp: mỗi bộ một họa tiết, một dáng hộp; hộp mắt hiếm đổi màu theo mắt ================= */
const EB={2:['#3fb9f0','#dff6ff'],8:['#17b3a2','#d3fff8'],3:['#ffb90f','#fff5cf'],4:['#ff74a6','#ffe6ef'],9:['#f07a22','#ffe8d0'],5:['#c2002b','#ffd3da'],10:['#0a9150','#d0ffe3'],6:['#8fd3f2','#ffffff'],11:['#47209c','#e6d9ff'],7:['#ff5f9a','#ffffff']};
const TIER8=[-1,2,8,3,4,9,5,10,6,11,7],W8=[72,7,5,4,3.5,2.7,2,1.5,1.1,.8,.4],bxN=e=>e<0?'Hộp bí ẩn':'Hộp '+EYE[e].n.toLowerCase(),bxC=(s,e)=>e<0?[s.c,s.c2]:EB[e],nxt=e=>TIER8[TIER8.indexOf(e)+1];
const MO=(()=>{const F=(c,col)=>{c.fillStyle=col;c.fill()},A=(c,x,y,r,col)=>{c.beginPath();c.arc(x,y,r,0,TAU);F(c,col)},E=(c,x,y,a,b,r,col)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,TAU);F(c,col)},P=(c,p,col)=>{c.beginPath();p.forEach(q=>c.lineTo(...q));c.closePath();F(c,col)},R=(c,x,y,w,h,r,col)=>{c.beginPath();c.roundRect(x,y,w,h,r);F(c,col)},L=(c,p,w,col)=>{c.beginPath();p.forEach(q=>c.lineTo(...q));c.lineWidth=w;c.lineCap=c.lineJoin='round';c.strokeStyle=col;c.stroke()},ST=(c,x,y,r,col,n=5,k=.45)=>{c.beginPath();for(let i=0;i<n*2;i++){const q=i%2?r*k:r,a=i/n/2*TAU;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.closePath();F(c,col)},FL=(c,x,y,r,col,n=5,m='#ffd54a')=>{for(let i=0;i<n;i++){const a=i/n*TAU;E(c,x+Math.sin(a)*r*.55,y-Math.cos(a)*r*.55,r*.3,r*.45,a,col)}A(c,x,y,r*.25,m)};
 return{'Tiệm Kẹo':c=>{P(c,[[-.5,0],[-1,-.4],[-1,.4]],'#ff5f8f');P(c,[[.5,0],[1,-.4],[1,.4]],'#ff5f8f');A(c,0,0,.58,'#fff');for(let i=0;i<3;i++){c.beginPath();c.moveTo(0,0);c.arc(0,0,.58,i*TAU/3,i*TAU/3+1);F(c,'#ff5f8f')}},
 'Bánh Ngọt':c=>{P(c,[[-.6,.1],[.6,.1],[.42,.9],[-.42,.9]],'#c9803f');for(const[x,y,r]of[[-.35,-.05,.36],[.35,-.05,.36],[0,-.35,.4]])A(c,x,y,r,'#fff');A(c,0,-.78,.18,'#e8304f')},
 'Bữa Sáng':c=>{for(const[x,y,r]of[[-.35,.1,.55],[.3,-.2,.6],[.25,.35,.5]])A(c,x,y,r,'#fff');A(c,0,0,.38,'#ffb515')},
 'Vườn Rau Củ':c=>{P(c,[[-.35,-.35],[.35,-.35],[0,1]],'#ff8a2a');for(const a of[-.5,0,.5])E(c,a*.6,-.65,.13,.36,a,'#2f8f3a')},
 'Trái Cây Mọng':c=>{c.beginPath();c.moveTo(0,.95);c.bezierCurveTo(-1.1,.1,-.7,-.6,0,-.45);c.bezierCurveTo(.7,-.6,1.1,.1,0,.95);F(c,'#e8304f');for(const[x,y]of[[-.3,0],[.3,0],[0,.35],[0,-.15]])E(c,x,y,.05,.09,0,'#ffe27a');ST(c,0,-.55,.42,'#3fa34d')},
 'Quán Việt Nam':c=>{P(c,[[0,-.6],[.95,.4],[-.95,.4]],'#f0c878');L(c,[[-.62,.1],[.62,.1]],.05,'#b8812f');L(c,[[-.32,-.2],[.32,-.2]],.05,'#b8812f');L(c,[[-.5,.45],[0,.9],[.5,.45]],.08,'#e0452f')},
 'Vườn Côn Trùng':c=>{A(c,0,.1,.68,'#e8304f');A(c,0,-.55,.32,'#35161f');L(c,[[0,-.4],[0,.76]],.07,'#35161f');for(const[x,y]of[[-.33,0],[.33,0],[-.28,.42],[.28,.42]])A(c,x,y,.13,'#35161f')},
 'Đại Dương':c=>{E(c,-.1,0,.62,.42,0,'#ff9a3d');P(c,[[.4,0],[.95,-.42],[.95,.42]],'#ff7a1f');A(c,-.4,-.08,.09,'#35161f');L(c,[[-.1,-.36],[-.1,.36]],.12,'#fff')},
 'Thời Tiết':c=>{ST(c,.35,-.35,.62,'#ffc21f',9,.7);for(const[x,y,r]of[[-.42,.25,.34],[0,.05,.44],[.42,.28,.32]])A(c,x,y,r,'#fff');R(c,-.7,.25,1.4,.34,.17,'#fff')},
 'Quái Vật Nhí':c=>{R(c,-.7,-.55,1.4,1.4,.5,'#59d08a');A(c,0,-.05,.38,'#fff');A(c,0,0,.18,'#35161f');P(c,[[-.6,-.4],[-.45,-1],[-.2,-.5]],'#ffc21f');P(c,[[.6,-.4],[.45,-1],[.2,-.5]],'#ffc21f');P(c,[[-.25,.5],[-.05,.5],[-.15,.75]],'#fff');P(c,[[.25,.5],[.05,.5],[.15,.75]],'#fff')},
 'Vũ Trụ':c=>{A(c,0,0,.52,'#ffb53d');c.save();c.rotate(-.35);c.scale(1,.32);c.beginPath();c.arc(0,0,.9,0,TAU);c.lineWidth=.17;c.strokeStyle='#ff8fc0';c.stroke();c.restore();c.beginPath();c.arc(0,0,.52,Math.PI-.35,TAU-.35);F(c,'#ffb53d')},
 'Khủng Long Con':c=>{E(c,0,.15,.58,.5,0,'#fff');for(const x of[-.5,0,.5])E(c,x,-.5+Math.abs(x)*.35,.2,.3,x*.6,'#fff')},
 'Giáng Sinh':c=>{P(c,[[0,-1],[.45,-.3],[-.45,-.3]],'#1f8f4d');P(c,[[0,-.6],[.62,.15],[-.62,.15]],'#1f8f4d');P(c,[[0,-.15],[.8,.65],[-.8,.65]],'#1f8f4d');R(c,-.13,.65,.26,.3,.03,'#8a4a1c');ST(c,0,-.95,.25,'#ffd54a');for(const[x,y]of[[-.25,0],[.2,.2],[-.3,.45],[.42,.5]])A(c,x,y,.09,'#ff4d6d')},
 'Thể Thao':c=>{A(c,0,0,.75,'#fff');ST(c,0,0,.3,'#35161f',5,.8);for(let i=0;i<5;i++){const a=i/5*TAU;L(c,[[Math.sin(a)*.3,-Math.cos(a)*.3],[Math.sin(a)*.6,-Math.cos(a)*.6]],.07,'#35161f');A(c,Math.sin(a)*.66,-Math.cos(a)*.66,.1,'#35161f')}},
 'Rạp Xiếc':c=>{for(let i=0;i<4;i++)P(c,[[0,-.75],[-.9+i*.45,.05],[-.45+i*.45,.05]],i%2?'#fff':'#e0353c');for(let i=0;i<4;i++)P(c,[[-.75+i*.375,.05],[-.375+i*.375,.05],[-.375+i*.375,.8],[-.75+i*.375,.8]],i%2?'#e0353c':'#fff');P(c,[[0,-1.05],[.35,-.9],[0,-.75]],'#ffc21f')},
 'Ban Nhạc Nhí':c=>{L(c,[[-.3,.5],[-.3,-.7],[.55,-.9],[.55,.3]],.15,'#ff5f9a');E(c,-.5,.55,.3,.22,-.3,'#ff5f9a');E(c,.35,.35,.3,.22,-.3,'#ff5f9a')},
 'Xứ Cổ Tích':c=>{R(c,-.4,-.25,.8,1.1,.02,'#fff');for(const x of[-.65,.65]){R(c,x-.2,-.1,.4,.95,.02,'#ffd9ec');P(c,[[x-.28,-.1],[x+.28,-.1],[x,-.65]],'#b06bd8')}P(c,[[-.42,-.25],[.42,-.25],[0,-1]],'#ff5f9a');c.beginPath();c.arc(0,.5,.17,Math.PI,0);c.lineTo(.17,.85);c.lineTo(-.17,.85);F(c,'#8a5a2c')},
 'Tết Rộn Ràng':c=>FL(c,0,0,1,'#ffc21f',5,'#d62839'),
 'Mimo Đi Làm':c=>{L(c,[[-.28,-.4],[-.28,-.65],[.28,-.65],[.28,-.4]],.11,'#6b3a1c');R(c,-.8,-.42,1.6,1.15,.16,'#a8622c');R(c,-.8,.05,1.6,.13,0,'#6b3a1c');R(c,-.13,-.02,.26,.28,.05,'#ffd54a')},
 'Mimo Bốn Mùa':c=>{c.beginPath();c.moveTo(0,-.95);c.quadraticCurveTo(.95,-.1,0,.6);c.quadraticCurveTo(-.95,-.1,0,-.95);F(c,'#ff8f3d');L(c,[[0,-.6],[0,.95]],.08,'#a84a1c');for(const y of[-.2,.1])L(c,[[-.28,y-.2],[0,y],[.28,y-.2]],.06,'#a84a1c')},
 'Mimo Ngủ Ngoan':c=>{c.beginPath();c.arc(0,0,.8,.6,TAU-1.6);c.arc(.35,-.2,.62,TAU-1.9,.75,true);F(c,'#ffd54a');ST(c,.5,-.1,.24,'#fff')},
 'Bủm Phá Phách':c=>{A(c,-.08,.15,.62,'#35161f');A(c,-.28,-.05,.13,'#fff');L(c,[[.3,-.35],[.5,-.6],[.7,-.6]],.1,'#a8622c');ST(c,.8,-.62,.3,'#ffb515',7)},
 'Bủm Ăn Vặt':c=>{for(const[x,a]of[[-.38,-.2],[-.13,-.05],[.13,.08],[.38,.2]]){c.save();c.translate(x,-.35);c.rotate(a);R(c,-.1,-.55,.2,1,.04,'#ffd54a');c.restore()}P(c,[[-.62,-.1],[.62,-.1],[.45,.9],[-.45,.9]],'#e8304f');R(c,-.2,.2,.4,.35,.1,'#fff')},
 'Bủm Vườn Bí Mật':c=>{L(c,[[0,.1],[0,.95]],.11,'#2f8f3a');E(c,.3,.62,.28,.13,-.5,'#2f8f3a');FL(c,0,-.25,.8,'#ff8fc8',6)}}})();
const SHB={'Tiệm Kẹo':'drum','Bữa Sáng':'gable','Trái Cây Mọng':'gable','Vườn Côn Trùng':'hex','Đại Dương':'drum','Vũ Trụ':'hex','Rạp Xiếc':'tent','Ban Nhạc Nhí':'drum','Xứ Cổ Tích':'tent','Mimo Bốn Mùa':'gable','Bủm Vườn Bí Mật':'gable','Thể Thao':'hex'},shB=s=>SHB[s.n]||'box';
const AT={},atK=(s,e)=>s.n+'|'+e;
function atlas(s,e){const K=atK(s,e);if(AT[K])return AT[K];const[c1,c2]=bxC(s,e),r=TIER8.indexOf(e),mot=(c,x,y,k,a=0)=>{c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);MO[s.n](c);c.restore()},txt=(c,t,x,y,z,w,col,o)=>{c.textAlign='center';c.textBaseline='middle';do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z--}while(c.measureText(t).width>w);if(o){c.strokeStyle=o;c.lineWidth=7;c.lineJoin='round';c.strokeText(t,x,y)}c.fillStyle=col;c.fillText(t,x,y)};
  const bg=(c,x,y,w,h)=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();if(e===7){const g=c.createLinearGradient(x,y,x+w,y+h);['#ff4d6d','#ff9a3d','#ffe14d','#4fd17a','#36b8f0','#7a6bff','#e05cff'].forEach((q,i)=>g.addColorStop(i/6,q));c.fillStyle=g}else c.fillStyle=c1;c.fillRect(x,y,w,h);
    if(e===11){const g=c.createRadialGradient(x+w*.35,y+h*.4,10,x+w/2,y+h/2,w);g.addColorStop(0,'#c56bff');g.addColorStop(.45,'#6a35c8');g.addColorStop(1,'#1c0f5a');c.fillStyle=g;c.fillRect(x,y,w,h);c.fillStyle='#fff';for(let i=0;i<46;i++){c.beginPath();c.arc(x+(i*73)%w,y+(i*131)%h,i%6?1.6:3.6,0,TAU);c.fill()}}
    if([5,6,10].includes(e))for(let i=0;i<24;i++){c.fillStyle=['#ffffff66','#ffffff2a','#00000018'][i%3];const a=x+(i%4)*w/3-20,b=y+(i/4|0)*h/5-20,k=w/3;c.beginPath();c.moveTo(a,b);c.lineTo(a+k,b+k*.3);c.lineTo(a+k*.4,b+k);c.fill()}
    if(e===8){c.strokeStyle='#ffffff55';c.lineWidth=11;c.beginPath();for(let a=0;a<44;a+=.2)c.lineTo(x+w/2+Math.cos(a)*a*5.4,y+h/2+Math.sin(a)*a*5.4);c.stroke()}
    if(e===9)for(let i=0;i<7;i++){c.fillStyle='#ffffff40';c.beginPath();c.ellipse(x+w/2,y+i*h/6,w*.62,9,i%2?.16:-.16,0,TAU);c.fill()}
    if(e===2)for(let i=0;i<16;i++){c.fillStyle='#ffffff55';c.beginPath();c.arc(x+(i*61)%w,y+(i*89)%h,5+i%4*5,0,TAU);c.fill()}if(e===3)for(let i=0;i<12;i++)starP(c,x+(i*83)%w,y+(i*59)%h,11+i%3*6,'#ffffff88');if(e===4)for(let i=0;i<14;i++)HRT(c,x+(i*83)%w,y+(i*59)%h,9+i%3*4,'#ffffff88');c.restore()};
  const t=tex(512,512,(c,w,h)=>{c.fillStyle=c1;c.fillRect(0,0,w,h);
    // mặt trước
    bg(c,0,0,256,320);c.save();c.beginPath();c.rect(0,0,256,320);c.clip();const L=s.f[0].box;if(e<0){c.globalAlpha=.5;for(const[x,y,k,a]of[[24,84,22,-.3],[232,92,22,.3],[22,250,24,.2],[236,244,24,-.2]])mot(c,x,y,k,a);c.globalAlpha=1}
    c.fillStyle=c2;c.beginPath();const k=L%4;if(k===0)c.arc(128,166,98,0,TAU);else if(k===1){c.arc(128,162,92,Math.PI,0);c.lineTo(220,262);c.lineTo(36,262)}else if(k===2)c.roundRect(28,66,200,196,46);else for(let i=0;i<60;i++){const a=i/60*TAU,q=94+Math.abs(Math.sin(a*4))*10;c.lineTo(128+Math.cos(a)*q,166+Math.sin(a)*q)}c.fill();c.save();c.clip();for(const[x,y,q,a]of[[62,120,26,-.3],[196,116,26,.3],[128,88,20,0]])mot(c,x,y,q,a);c.restore();
    if(e<0){c.drawImage(s.f[1].im,14,150,104,104);c.drawImage(s.f[2].im,138,150,104,104);c.drawImage(s.f[0].im,46,90,164,164)}else c.drawImage(shot(figure(s.f[0],e),1,1),24,68,208,208);
    mot(c,34,270,24,-.15);mot(c,222,270,24,.15);
    c.fillStyle='#fff';c.beginPath();c.roundRect(10,10,236,46,20);c.fill();txt(c,s.n,128,35,34,214,e<0?c1:e===6?'#2577a8':e===7?'#b5268f':c1);
    c.fillStyle=e<0?'#4a1430':'#fff';c.beginPath();c.roundRect(e<0?92:22,264,e<0?72:212,46,23);c.fill();if(e<0)txt(c,'?',128,290,44,60,'#ffd54a');else txt(c,EYE[e].n,128,289,30,190,e===6?'#2577a8':e===7?'#b5268f':c1);
    if(r>=6){c.strokeStyle='#ffe27a';c.lineWidth=9;c.strokeRect(4,4,248,312)}else if(r>0){c.strokeStyle='#ffffffcc';c.lineWidth=6;c.strokeRect(3,3,250,314)}c.restore();
    // mặt hông
    bg(c,256,0,256,320);c.save();c.beginPath();c.rect(256,0,256,320);c.clip();for(let i=0;i<9;i++)mot(c,300+(i%3)*84,52+(i/3|0)*108,31,((i*7)%5-2)*.12);c.restore();
    // nắp
    c.fillStyle=e<0?c2:e===11?'#7a45d8':c2;c.fillRect(0,320,192,192);mot(c,96,416,62);c.strokeStyle=c1;c.lineWidth=12;c.strokeRect(6,326,180,180);
    // mái sọc
    c.save();c.beginPath();c.rect(192,320,192,192);c.clip();for(let i=0;i<6;i++){c.fillStyle=i%2?'#fff':e===11?'#6a35c8':c1;c.fillRect(192+i*32,320,32,192)}c.restore()});
  t.anisotropy=8;const gem=r>=7,m=std('#f6f6f6',gem?.25:.55,{map:t,envMapIntensity:gem?.5:.24});return AT[K]={t,m}}
const HRT=(c,x,y,r,f)=>{c.fillStyle=f;c.beginPath();c.moveTo(x,y+r);c.bezierCurveTo(x-r*1.6,y-r*.1,x-r*.8,y-r*1.2,x,y-r*.35);c.bezierCurveTo(x+r*.8,y-r*1.2,x+r*1.6,y-r*.1,x,y+r);c.fill()};
const frontC=(s,e)=>{const a=atlas(s,e),k=document.createElement('canvas');k.width=256;k.height=320;k.getContext('2d').drawImage(a.t.image,0,0,256,320,0,0,256,320);return k},frontU=(s,e)=>{const a=atlas(s,e);return a.u||(a.u=frontC(s,e).toDataURL('image/jpeg',.85))};
const BG={};function boxGeo(sh){if(BG[sh])return BG[sh];const d=BXS[sh].map(v=>v*CK.sc),p=[],n=[],u=[],FR=[0,0,256,320],SI=[256,0,512,320],TO=[0,320,192,512],RO=[192,320,384,512];
  const V=(a,uv)=>{p.push(...a);u.push(uv[0]/512,1-uv[1]/512)},tri=(a,b,c,A,B,C)=>{const q=new V3(...b).sub(new V3(...a)).cross(new V3(...c).sub(new V3(...a))).normalize();V(a,A);V(b,B);V(c,C);for(let i=0;i<3;i++)n.push(q.x,q.y,q.z)},quad=(a,b,c,e,[x0,y0,x1,y1])=>{x0+=2;y0+=2;x1-=2;y1-=2;tri(a,b,c,[x0,y1],[x1,y1],[x1,y0]);tri(a,c,e,[x0,y1],[x1,y0],[x0,y0])}; // a trái dưới, b phải dưới, c phải trên, e trái trên
  if(sh==='drum'||sh==='hex'){const N=sh==='hex'?6:32,[r,h]=d,Y=h/2,at=i=>{const a=(i-.5)/N*TAU;return[Math.sin(a)*r,Math.cos(a)*r]},m=[],un=i=>{const f=((i-.5)/N*2+.5);return f};
    for(let i=0;i<N;i++){const[a,b]=at(i),[c,e]=at(i+1),f=(((i-.5)/N*2+.5)%1+1)%1,g=f+2/N,cl=v=>2+clamp(v,0,1)*252;tri([a,-Y,b],[c,-Y,e],[c,Y,e],[cl(f),318],[cl(g),318],[cl(g),2]);tri([a,-Y,b],[c,Y,e],[a,Y,b],[cl(f),318],[cl(g),2],[cl(f),2]);for(const s of[1,-1]){const q=s>0?[[a,b],[c,e]]:[[c,e],[a,b]],U=v=>[96+v[0]/r*90,416+v[1]/r*90];tri([0,s*Y,0],[q[0][0],s*Y,q[0][1]],[q[1][0],s*Y,q[1][1]],[96,416],U(q[0]),U(q[1]))}}}
  else{const[X,Y,Z]=d.map(v=>v/2),e=sh==='box'?Y:Y-.17;quad([-X,-Y,Z],[X,-Y,Z],[X,e,Z],[-X,e,Z],FR);quad([X,-Y,-Z],[-X,-Y,-Z],[-X,e,-Z],[X,e,-Z],FR);quad([X,-Y,Z],[X,-Y,-Z],[X,e,-Z],[X,e,Z],SI);quad([-X,-Y,-Z],[-X,-Y,Z],[-X,e,Z],[-X,e,-Z],SI);quad([-X,-Y,-Z],[X,-Y,-Z],[X,-Y,Z],[-X,-Y,Z],TO);
    if(sh==='box')quad([-X,e,Z],[X,e,Z],[X,e,-Z],[-X,e,-Z],TO);else if(sh==='gable'){quad([-X,e,Z],[X,e,Z],[X,Y,0],[-X,Y,0],TO);quad([X,e,-Z],[-X,e,-Z],[-X,Y,0],[X,Y,0],TO);tri([X,e,Z],[X,e,-Z],[X,Y,0],[260,120],[508,120],[384,20]);tri([-X,e,-Z],[-X,e,Z],[-X,Y,0],[260,120],[508,120],[384,20])}
    else for(const[a,b]of[[[-X,Z],[X,Z]],[[X,Z],[X,-Z]],[[X,-Z],[-X,-Z]],[[-X,-Z],[-X,Z]]])tri([a[0],e,a[1]],[b[0],e,b[1]],[0,Y,0],[194,510],[382,510],[288,322])}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));return BG[sh]=g}
const twS=(()=>{const s=new THREE.Shape();for(let k=0;k<8;k++){const q=k%2?.03:.13,a=k/8*TAU;s[k?'lineTo':'moveTo'](Math.sin(a)*q,Math.cos(a)*q)}return new THREE.ShapeGeometry(s)})();
function bxMesh(s,e){const m=new THREE.Mesh(boxGeo(shB(s)),atlas(s,e).m);m.castShadow=m.receiveShadow=true;return m}

/* ================= Máy gắp blind box ================= */
const b8=mkScene('#fff','#cbb8ff',.85);backdrop(b8,'#b9a2f2','#c3aef6','#8d74d6');b8.children.forEach(l=>{if(l.isDirectionalLight){l.position.set(-2.5,10,9);Object.assign(l.shadow.camera,{left:-4,right:4,top:5,bottom:-6});l.shadow.camera.updateProjectionMatrix()}});
let CR=null,b8S=0,b8A=0,miss8=0,sp8=[],roof8,lk8=false,won8=0,shk8=0;const N8=21,C8={led:[]};
{const wh_=std('#fffaf3',.35),li=std('#8e6fe8',.3),mi=std('#ffd24d',.28),pk=std('#ff7fb0',.3),X=CX,Z=CZ_,q=CR0;
  const wt=tex(820,760,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#ffd1e6');g.addColorStop(1,'#d9ccff');c.fillStyle=g;c.fillRect(0,0,w,h);c.font='800 74px "Baloo 2",system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';for(let j=0;j<6;j++)for(let i=0;i<7;i++){const x=i*136+(j%2)*68,y=66+j*124;c.save();c.translate(x,y);c.rotate((i+j)%2?.2:-.2);c.fillStyle='#ffffff88';if((i+j)%3)starP(c,0,0,26,'#ffffff88');else c.fillText('?',0,0);c.restore()}});
  put(box(X*2,3.9,.08),std('#fff',.8,{map:wt,envMapIntensity:.35}),0,1.9,-Z-.05,b8);
  put(box(X-q.x1,.1,Z*2),std('#fff0f7',.7),(X+q.x1)/2,-.05,0,b8);put(box(q.x1-q.x0,.1,q.z0+Z),std('#fff0f7',.7),(q.x0+q.x1)/2,-.05,(q.z0-Z)/2,b8);
  const ac=std('#ff8fc0',.1,{transparent:true,opacity:.34,depthWrite:false});put(box(.05,q.h,q.z1-q.z0),ac,q.x1,q.h/2,(q.z0+q.z1)/2,b8,0);put(box(q.x1-q.x0,q.h,.05),ac,(q.x0+q.x1)/2,q.h/2,q.z0,b8,0);put(box(.09,.05,q.z1-q.z0+.05),wh_,q.x1,q.h,(q.z0+q.z1)/2,b8);put(box(q.x1-q.x0,.05,.09),wh_,(q.x0+q.x1)/2,q.h,q.z0,b8);put(box(q.x1-q.x0,.05,q.z1-q.z0),std('#3a2466',.9),(q.x0+q.x1)/2,-.8,(q.z0+q.z1)/2,b8);
  const gl=std('#cfe6ff',.05,{transparent:true,opacity:.16,depthWrite:false});for(const s of[-1,1]){put(box(.05,3.9,Z*2),gl,s*(X+.03),1.9,0,b8,0);for(const z of[-1,1])put(RB(.24,4.2,.24,.08),wh_,s*(X+.13),1.9,z*(Z+.08),b8)}
  // thân máy chữ nhật
  put(RB(X*2+.6,2.3,Z*2+.5,.16),li,0,-1.24,0,b8);put(RB(X*2+.66,.2,Z*2+.56,.08),mi,0,-.14,0,b8);put(RB(1.15,.95,.1,.12),pk,-1.42,-1.08,Z+.25,b8);put(RB(.9,.68,.12,.08),std('#3a2466',.5),-1.42,-1.1,Z+.27,b8);
  C8.leg=tex(1024,360,()=>{});put(new THREE.PlaneGeometry(2.75,.967),flat('#fff',{map:C8.leg,transparent:true}),.62,-1.08,Z+.3,b8,0);
  roof8=new THREE.Group();roof8.position.y=-.42;b8.add(roof8);put(RB(X*2+.6,1.05,Z*2+.4,.2),li,0,4.85,0,roof8);C8.sg=tex(1024,190,()=>{});put(RB(X*2+.1,.82,.1,.2),wh_,0,4.87,Z+.22,roof8);put(new THREE.PlaneGeometry(X*2-.1,.74),flat('#fff',{map:C8.sg,transparent:true}),0,4.86,Z+.32,roof8,0);
  for(let i=0;i<22;i++){const m=flat('#fff');put(bit,m,-X-.13+i*(X*2+.26)/21,4.36,Z+.24,roof8,0).scale.setScalar(.06);C8.led.push(m)}
  put(box(X*2,.09,.09),chrome,0,3.9,-Z+.15,b8);put(box(X*2,.09,.09),chrome,0,3.9,Z-.15,b8);C8.bar=put(box(.12,.12,Z*2-.3),chrome,0,3.84,0,b8);C8.cart=put(RB(.5,.26,.5,.08),pk,0,3.76,0,b8);C8.rope=put(cyl(.028,.028,1,10),std('#5a4a78',.5),0,3.5,0,b8);
  C8.hub=new THREE.Group();b8.add(C8.hub);put(cyl(.19,.23,.2,24),pk,0,.06,0,C8.hub);put(cyl(.09,.13,.22,18),chrome,0,.24,0,C8.hub);put(bit,mi,0,-.06,0,C8.hub).scale.set(.15,.07,.15);
  C8.f=[0,1,2,3].map(i=>{const g=new THREE.Group(),a=CK.rot+i*Math.PI/2,at=k=>new V3(Math.cos(a)*(FP[k][0]-.13),FP[k][1],Math.sin(a)*(FP[k][0]-.13));for(let k=0;k<3;k++){const A=at(k),B=at(k+1),o=put(cyl(.036,.036,A.distanceTo(B),12),chrome,0,0,0,g);o.position.copy(A).lerp(B,.5);o.quaternion.setFromUnitVectors(new V3(0,1,0),B.clone().sub(A).normalize());const j=put(bit,k===2?pk:chrome,B.x,B.y,B.z,g);j.scale.setScalar(k===2?.055:.04)}b8.add(g);return g});
  C8.aim=put(new THREE.RingGeometry(.2,.26,36),flat('#fff',{transparent:true,opacity:.95,depthWrite:false}),0,.05,0,b8,0);C8.aim.rotation.x=-Math.PI/2;C8.aim.renderOrder=3}
function b8Art(){const T=(t,w,h,f)=>{const c=t.image.getContext('2d');c.clearRect(0,0,w,h);c.textAlign='center';c.textBaseline='middle';f(c);t.needsUpdate=true};T(C8.sg,1024,190,c=>{c.fillStyle='#7a56dc';let z=150;do{c.font=`800 ${z}px "Baloo 2",system-ui,sans-serif`;z-=3}while(c.measureText('Gắp Blind Box').width>930);c.fillText('Gắp Blind Box',512,104)});
  T(C8.leg,1024,360,c=>{c.fillStyle='#fff';c.beginPath();c.roundRect(4,4,1016,352,46);c.fill();TIER8.slice(1).forEach((e,i)=>{const x=108+(i%5)*202,y=92+(i/5|0)*172;c.fillStyle=EB[e][0];if(e===7){const g=c.createLinearGradient(x-50,0,x+50,0);['#ff4d6d','#ffb53d','#4fd17a','#36b8f0','#b05cff'].forEach((q,k)=>g.addColorStop(k/4,q));c.fillStyle=g}c.beginPath();c.roundRect(x-44,y-52,88,76,14);c.fill();c.fillStyle='#4a1430';c.font='800 37px "Baloo 2",system-ui,sans-serif';c.fillText(EYE[e].n.replace('Mắt ','').replace(/^./,q=>q.toUpperCase()),x,y+52,190)})})}
let RAP=null;const loadR=()=>RAP||(RAP=(async()=>{const m=await import(RAPURL),R=m.default?.World?m.default:m;await R.init();return R})().catch(e=>{RAP=null;throw e}));
const roll8=()=>{let r=Math.random()*W8.reduce((a,b)=>a+b,0),i=W8.findIndex(q=>(r-=q)<0);return atK(BOX[Math.random()*BOX.length|0],TIER8[Math.max(0,i)])},de8=k=>{const[n,e]=k.split('|');return[BOX.find(b=>b.n===n),+e]},ok8=k=>{if(typeof k!=='string')return false;const[s,e]=de8(k);return!!s&&TIER8.includes(e)&&k===atK(s,e)};
function put8(key,x,y,z,tilt){const[s,e]=de8(key),r=TIER8.indexOf(e),o=CR.add(shB(s),x,y,z,1+r*.06,tilt);o.key=key;o.e=e;o.s=s;o.m3=bxMesh(s,e);if(r>=6){o.tw=[0,1,2].map(i=>{const t=new THREE.Mesh(twS,flat('#fff7c8',{transparent:true,depthWrite:false}));b8.add(t);return t})}b8.add(o.m3);return o}
function rm8(o){b8.remove(o.m3);o.tw?.forEach(t=>b8.remove(t));if(!CR.l.some(q=>q!==o&&q.key===o.key)&&AT[o.key]){setTimeout(()=>{if(AT[o.key]&&!CR.l.some(q=>q.key===o.key)&&!un){AT[o.key].t.dispose()}},9000)}}
const keep8=()=>{S.bp=CR.l.map(o=>o.key).slice(0,N8)};
async function fill8(l){for(const o of CR.l){rm8(o);CR.w.removeRigidBody(o.b)}CR.l=[];CR.tg=null;for(let i=0;i<N8;i++)put8(l[i]||roll8(),i<15?-.72+(i%5)*.6:-.4+(i%3)*.9,.45+(i/5|0)*.12+(i>14?.9:0),(i<15?-.85+((i/5|0)*.85):-.4+((i/3|0)%2)*.8),i%4===0);
  if(!l.length){const r=CR.l.filter(o=>TIER8.indexOf(o.e)>=5).length;if(!r){const o=CR.l[6];rm8(o);o.e=TIER8[5+(Math.random()*3|0)];o.key=atK(o.s,o.e);o.m3=bxMesh(o.s,o.e);b8.add(o.m3)}}
  for(const o of CR.l)if(o.b.translation().x<-.85&&o.b.translation().z>0)o.b.setTranslation({x:.6,y:2.4,z:0},true);for(let i=0;i<700;i++){for(const o of CR.step())rm8(o);if(i%90===89)await new Promise(r=>setTimeout(r))}while(CR.l.length<N8)put8(roll8(),rnd(-.3,1.5),1.9+Math.random(),rnd(-.8,.8),1);for(let i=0;i<260;i++)for(const o of CR.step())rm8(o);keep8()}
async function b8Load(){if(CR||b8S)return;b8S=1;ui();say('Đang xếp blind box vào máy, đợi xíu nha...');b8Art();try{const R=await loadR(),c=new Crane(R);CR=c;await fill8((S.bp||[]).filter(ok8));c.on=on8;b8S=2;save();say(HI8())}catch(e){CR=null;b8S=0;say('Không nạp được máy này. Kiểm tra mạng rồi vào lại nhé. iPhone cần iOS 16.4 trở lên.')}ui();kho8()}
const HI8=()=>{const r=CR?.l.slice().sort((a,b)=>TIER8.indexOf(b.e)-TIER8.indexOf(a.e))[0];return r&&TIER8.indexOf(r.e)>=6?`Trong máy đang có ${bxN(r.e).toLowerCase()} kìa!`:'Màu vỏ hộp cho biết bên trong là mắt gì. Canh giữa hộp rồi bấm Gắp!'};
function on8(s){if(s==='close')beep(180,.12,'square',.05,90);else if(s==='lift')beep(420,.08,'square',.04,620);else if(s==='carry'){beep(150,.08,'square',.04);if(!CR.c.had)say('Hụt rồi! Canh ngay giữa hộp, chỗ có khe hở cho càng lọt xuống.');else say(TIER8.indexOf(CR.c.had.e)>=6?'Dính hộp hiếm rồi, đừng rớt nha!!!':'Dính rồi, giữ chặt nha...')}else if(s==='slip'&&CR.c.st==='carry'){say('Ôi, tuột mất rồi!');beep(500,.35,'triangle',.1,140)}
  else if(s==='idle'){if(won8)miss8=0;else miss8++;won8=0;lk8=false;if(miss8>=3)say('Càng đang sung! Lượt này kẹp chắc hơn hẳn.');else if(S.xu<10)say('Chưa đủ 10 xu. Chơi mấy máy kia kiếm thêm xu nhé.');ui()}else if(s==='drop')ui()}
function go8(){if(!CR||b8S<2||CR.c.st!=='idle')return;if(S.xu<10){say('Máy này 10 xu một lượt. Bạn chưa đủ xu.');return}const h=CR.hub.translation();if(h.x<CR0.x1+.25&&h.z>CR0.z0-.2){say('Càng đang ở trên máng ra quà. Gạt cần qua chỗ mấy cái hộp trước đã.');return}S.xu-=10;nud=1;won8=0;lk8=miss8>=3;save();CR.go(rnd(.8,1.25)*(lk8?1.9:1));say(lk8?'Càng sung, kẹp chắc nè...':'Đang thả càng...');beep(700,.25,'sawtooth',.03,300);ui()}
function nud8(){if(!CR||b8S<2||!nud)return;nud=0;CR.shake();shk8=1;beep(95,.25,'sawtooth',.09,45);say('Rầm! Hộp xê dịch rồi, coi có khe nào ngon không.');ui()}
function win8(o){won8++;rm8(o);S.ub[o.key]=(S.ub[o.key]|0)+1;const r=TIER8.indexOf(o.e);keep8();save();pop(frontU(o.s,o.e),bxN(o.e),`Bộ ${o.s.n}. Đã vào kho, chưa mở.`,r>=4,r>=4?4200:2800);say(r>=6?`Trời ơi, trúng ${bxN(o.e).toLowerCase()} luôn!`:`Trúng ${bxN(o.e).toLowerCase()} bộ ${o.s.n}!`);tune(r>=6?[523,659,784,1047,784,1047,1319,1568]:r?[523,659,784,1047,1319]:[523,659,784,1047]);if(!calm)party(r>=6?160:r?110:70);sp8.push(1);kho8()}
function draw8(dt){if(CR&&b8S===2){const s=Math.sin(cam.az),k=Math.cos(cam.az);let jx=0,jy=0;if(!open()){jx=(keys.r|0)-(keys.l|0)||joy.x;jy=(keys.u|0)-(keys.d|0)||joy.y;const m=Math.hypot(jx,jy);if(m>1){jx/=m;jy/=m}}b8A=Math.min(b8A+dt,.06);while(b8A>=1/120){b8A-=1/120;for(const o of CR.step(jx*k-jy*s,-jx*s-jy*k))win8(o)}
    if(sp8.length)sp8=sp8.map(t=>t-dt).filter(t=>{if(t>0)return 1;const o=put8(roll8(),rnd(-.2,1.4),2.6,rnd(-.7,.7),1);keep8();save();if(TIER8.indexOf(o.e)>=7&&CR.c.st==='idle')say(`Ô, ${bxN(o.e).toLowerCase()} vừa rớt vào máy!`)})}
  if(CR){for(const o of CR.l){const p=o.b.translation();o.m3.position.copy(p);o.m3.quaternion.copy(o.b.rotation());o.tw?.forEach((t,i)=>{const a=clock*.9+i*2.1,q=Math.abs(Math.sin(clock*2.6+i*1.4));t.position.set(p.x+Math.cos(a)*.34,p.y+.12+Math.sin(a*1.3)*.3,p.z+.36);t.quaternion.copy(camera.quaternion);t.scale.setScalar(.4+q);t.material.opacity=q})}
    const c=CR.c,h=CR.hub.translation(),A=vA.set(c.x,3.68,c.z),B=vB.set(h.x,h.y+.3,h.z);C8.hub.position.copy(h);C8.bar.position.x=C8.cart.position.x=c.x;C8.cart.position.z=c.z;C8.rope.position.copy(A).lerp(B,.5);C8.rope.scale.y=A.distanceTo(B);C8.rope.quaternion.setFromUnitVectors(vC.set(0,1,0),A.clone().sub(B).normalize());CR.f.forEach((f,i)=>{C8.f[i].position.copy(f.b.translation());C8.f[i].quaternion.copy(f.b.rotation())});
    const on=c.st==='idle'&&!(h.x<CR0.x1+.25&&h.z>CR0.z0-.2);C8.aim.visible=on;if(on){let y=0;for(const o of CR.l){const p=o.b.translation();if(Math.hypot(p.x-h.x,p.z-h.z)<.3)y=Math.max(y,p.y+BXS[o.sh][1]/2+.05)}C8.aim.position.set(h.x,y+.04,h.z);C8.aim.scale.setScalar(1+Math.sin(clock*6)*.07)}}
  if(!hold){const r=$('joy').clientWidth*.2,jx=(keys.r|0)-(keys.l|0)||joy.x,jy=(keys.u|0)-(keys.d|0)||joy.y;$('nub').style.transform=`translate(${jx*r}px,${-jy*r}px)`}
  shk8=Math.max(0,shk8-dt*2.5);b8.position.x=calm?0:Math.sin(clock*70)*shk8*.09;const f=CR&&CR.c.st!=='idle'||miss8>=3;C8.led.forEach((m,i)=>m.color.setHSL(f?((i*.05-clock)%1+1)%1:.13,1,(i+(clock*4|0))%2?.6:.85));roof8.visible=cam.el<.42}
/* ---------- kho hộp và tiệm ghép ---------- */
const lis8=e=>Object.entries(S.ub).filter(([k,n])=>n>0&&de8(k)[1]===e),cnt8=e=>lis8(e).reduce((a,[,n])=>a+n,0),tot8=()=>Object.values(S.ub).reduce((a,b)=>a+b,0);
function kho8(){const n=tot8(),can=TIER8.slice(0,-1).some(e=>cnt8(e)>=3);$('kb8').innerHTML=`Kho hộp${n?` (${n})`:''}`;$('kb8').classList.toggle('hot',can||n>0&&!can);if($('d8').open)khoUI()}
const dot8=e=>e===7?'linear-gradient(100deg,#ff4d6d,#ffb53d,#4fd17a,#36b8f0,#b05cff)':e<0?'#4a1430':EB[e][0];
function khoUI(t){if(t!==undefined)$('g8').innerHTML=t;const y=$('d8').scrollTop;$('l8').innerHTML=TIER8.map(e=>{const l=lis8(e),n=cnt8(e),x=nxt(e);return `<section class="t8${n?'':' z'}"><div class="h8"><i style="background:${dot8(e)}">${e<0?'?':''}</i><b>${bxN(e)}</b><span>${n} hộp</span></div>${n?`<ul class="gr">${l.map(([k,c])=>{const[s]=de8(k);return `<li><img src="${frontU(s,e)}" alt=""><i>×${c}</i>${s.n}<button data-o="${k}">Mở</button></li>`}).join('')}</ul>`:''}${x!=null?`<button class="m8" data-m="${e}" ${n<3?'disabled':''}>${n<3?`Cần 3 hộp để ghép (${n}/3)`:`Ghép 3 lấy 1 ${bxN(x).toLowerCase()}`}</button>`:n>=3?`<button class="m8" data-m="7">Đổi 3 lấy 30.000 điểm</button>`:''}</section>`}).reverse().join('');$('d8').scrollTop=y}
function merge8(e){if(cnt8(e)<3)return;const used=[];for(let i=0;i<3;i++){const[k]=lis8(e).sort((a,b)=>b[1]-a[1])[0];used.push(k);if(!--S.ub[k])delete S.ub[k]}
  if(e===7){addP(30000);save();tune([523,659,784,1047,1319,1568]);khoUI('<b>+30.000 điểm</b>');kho8();return}const x=nxt(e),s=de8(used[Math.random()*3|0])[0],k=atK(s,x);S.ub[k]=(S.ub[k]|0)+1;save();tune([523,659,784,1047,1319]);if(!calm)party(90);khoUI(`<img src="${frontU(s,x)}" alt=""><b>Ghép ra ${bxN(x).toLowerCase()} bộ ${s.n}!</b>`);kho8();$('d8').scrollTop=0}
function open8(k){if(!S.ub[k]||CR&&CR.c.st!=='idle'){if(CR&&CR.c.st!=='idle')khoUI('<b>Đợi càng về chỗ rồi mở hộp nhé.</b>');return}$('d8').close();const[s,e]=de8(k);if(!--S.ub[k])delete S.ub[k];sel=BOX.indexOf(s);area(2);unbox(0,e);un.back=1}
$('kb8').onclick=()=>{khoUI('');$('d8').showModal()};$('l8').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.o)open8(b.dataset.o);else merge8(+b.dataset.m)};

/* ================= Chuyển khu vực ================= */
const HELLO=['Gạt cần cho càng đung đưa tới con thú bạn thích rồi bấm Gắp.','Máy VIP: sàn xoay, càng yếu, quà xịn. Canh kỹ nha!'];
function area(i){if(i===tab)return;if(tab<2&&claw.st!=='idle'||tab===8&&CR&&CR.c.st!=='idle'){say('Đợi càng về chỗ đã nhé.');return}if(un||sp||jw)return;if(fc)$('fx').onclick();if(tab===4)stopAct(1);if(tab===6)save();tab=i;held=null;holdD=0;jo();
  $('win').className='';$('bb').style.opacity=0;$('bb').hidden=i!==4;bits.length=0;for(const[id,t]of[['sp',2],['wp',3],['rp',4],['rr_',4],['mp',5],['pu',6],['nav',7]])$(id).hidden=i!==t;$('ctl').hidden=i>1&&i!==8;$('kb8').hidden=i!==8;$('hm').hidden=i===7;cv.style.visibility=i===7?'hidden':'';beep(700,.05,'sine',.05);
  ptsUI();if(i>1){[shop,whl,room,pinS,psh,null,b8][i-2]?.add(paper);paper.rotation.y=0;document.body.style.background=['#ffcf62','#4db4e6','#7cc6b8','#79c98f','#7d8ff0','#ff9a8f','#b9a2f2'][i-2]}
  if(i===2)shopUI();else if(i===3)wheelUI('Ô to dễ trúng, ô nhỏ khó trúng. Đem thú gắp được đổi lượt quay nhé.');
  else if(i===4){roomSync();setMode(rmode);if(!kids.length&&rmode!==2)$('rm').textContent='Phòng còn trống. Mở blind box để có bé vào ở nhé.'}
  else if(i===5){mUI();if(mg.st==='idle')bsay('Mỗi lần một viên. Càng ít ô sáng thì quà càng xịn.')}
  else if(i===8){view(0);kho8();if(!CR)b8Load();else if(b8S===2)say(HI8())}
  else if(i===6){pUI();if(!PU)puLoad();else psay(PHI)}
  else if(i<2){scene.add(paper);machine(i);dress(i);say(i&&S.xu<10?'Máy VIP 10 xu một lượt. Bạn chưa đủ xu, gắp thêm ở máy thường nhé.':HELLO[i]);if(!i)hello()}ui()}
/* ================= Sảnh ================= */
const LOB=[[0,'Gắp thú','1 xu một lượt','#ff8f86',()=>BY['Gấu nâu'].src],[8,'Gắp Blind Box','10 xu, hộp theo màu mắt','#8d6fe6',()=>{const g=new THREE.Group();[['Xứ Cổ Tích',11,-.62,.1,0,.35],['Tết Rộn Ràng',5,.66,-.02,-.2,-.35],['Tiệm Kẹo',-1,.02,-.28,.55,.05]].forEach(([n,e,x,y,z,a])=>{const m=bxMesh(BOX.find(b=>b.n===n),e);m.scale.setScalar(2.6);m.position.set(x*1.35,y+.2,z);m.rotation.y=a;g.add(m)});return shot(g)}],[1,'Máy VIP','10 xu, quà xịn','#1f8a8c',()=>BY['Mèo thần tài'].src],[5,'Bắn bi','5 xu một viên','#5fb878',()=>{const g=new THREE.Group();const p=[[0,.0,.5],[-.75,-.35,0],[.78,-.3,0],[-.32,.75,-.2],[.5,.72,-.3]];p.forEach(([x,y,z],i)=>P3(g,bit,std(BC[i],.08,{envMapIntensity:1.1}),x,y,z,[.52,.52,.52]));return shot(g)}],[6,'Tháp xu','5 xu một lần thả','#6a7cf0',()=>{const g=new THREE.Group(),q=[std('#e3a21a',.3,{metalness:.35}),std('#fff',.35,{map:cface}),std('#fff',.35,{map:cface})];for(let i=0;i<9;i++){const c=put(cyl(.62,.62,.18,30),q,Math.sin(i*1.7)*.09-.25,-.85+i*.2,Math.cos(i*2.1)*.07,g);c.rotation.y=i}for(const[x,y,a]of[[.85,-.72,1.1],[.75,-.1,.5]]){const c=put(cyl(.5,.5,.16,30),q,x,y,.5,g);c.rotation.set(a,0,-.3)}g.rotation.x=.35;return shot(g)}],[2,'Blind box','Đổi thú hoặc điểm','#f0b23a',()=>thumb(BY['Mimo Phi Công'],5)],[3,'Vòng quay','Đổi thú lấy lượt','#3f9fd6',()=>{const g=new THREE.Group();const d=P3(g,new THREE.CircleGeometry(1.25,48),wfm[1],0,.2,.1);P3(g,new THREE.TorusGeometry(1.28,.1,12,48),gold,0,.2,.08);P3(g,bit,Q('#f2476a',.3),0,.2,.16,[.2,.2,.1]);return shot(g)}],[4,'Phòng','Xây nhà, chơi với bé','#5fae9f',()=>ithumb(IT.khinh)]];
function lobby(){$('nav').innerHTML='<h2>Hôm nay chơi gì?</h2><p id="lbm" hidden></p><p id="lbp">Bạn có <b class="dm"></b> điểm để đổi blind box</p>'+LOB.map(([t,n,d,c,f])=>`<button data-t="${t}" ${t===8?'class="w8"':''} style="background:${c}"><img src="${f()}" alt=""><span><b>${n}</b>${d}</span></button>`).join('')}
$('hm').onclick=()=>area(7);

/* ================= Góc nhìn ================= */
const VIEW=[[0,.16],[-1.25,.16],[1.25,.16],[0,1.22]],cam={az:0,el:.16,ta:0,te:.16};
function view(i){[cam.ta,cam.te]=VIEW[i];mark(i);beep(900,.04,'sine',.05)}
const mark=i=>document.querySelectorAll('#vw button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
let W=0,H=0,dpr=Math.min(2,devicePixelRatio||1);
function size(){W=innerWidth;H=innerHeight;if(!W||!H)return;rd.setPixelRatio(dpr);rd.setSize(W,H,false);camera.aspect=W/H}
function aimCam(dt){
  const top=document.querySelector('header').offsetHeight,t=Math.tan(15*Math.PI/180),wide=W>=760;
  if(tab===2){const bot=(un?$('ub'):$('sp')).offsetHeight,ah=Math.max(150,H-top-bot-8),d=Math.max(5.9/(2*t)*H/ah,(un?4.6:6.3)/(2*t*camera.aspect))+1+(un?2:0);camera.position.set(0,2.5,d);camera.lookAt(0,1.75,0);camera.setViewOffset(W,H,0,(bot-top)/2,W,H);return}
  if(tab===3){camWheel(top,t);return}if(tab===4){camRoom(top,t);return}if(tab>4&&tab!==8){camGame(top,t);return}const b_=tab===8;
  const k=calm?1:1-Math.exp(-dt*6);cam.az=lerp(cam.az,cam.ta,k);cam.el=lerp(cam.el,cam.te,k);
  const bot=(wide?$('mid'):$('ctl')).offsetHeight+(wide?34:6),ah=Math.max(180,H-top-bot),up=clamp((cam.el-.3)/.8,0,1),need=b_?lerp(6.75,6.0,up):lerp(6.7,5.9,up);
  const d=Math.max(need/(2*t)*H/ah,((b_?5.0:5.3)+1.5*Math.abs(Math.sin(2*cam.az))*(1-up))/(2*t*camera.aspect))+lerp(2.4,3.4,up),y=b_?lerp(1.8,1.1,up):lerp(2.25,1.3,up),c=Math.cos(cam.el);
  shake=Math.max(0,shake-dt*2.5);const j=calm?0:Math.sin(clock*70)*shake*.12;
  camera.position.set(Math.sin(cam.az)*c*d+j,y+Math.sin(cam.el)*d,Math.cos(cam.az)*c*d);camera.lookAt(j,y,0);
  camera.setViewOffset(W,H,0,(bot-top)/2,W,H);roof.visible=cam.el<.42;
}
/* ================= Vòng lặp ================= */
let last=0,acc=0,slow=0,clock=0;
function tick(){
  moveClaw(1/120);step();if(mc)disca+=spin/120;
  for(const t of toys)if(t.y<-.9){t.out=1;drop(t);win(t.t)}
  if(toys.some(t=>t.out))toys=toys.filter(t=>!t.out);
  if(spawn.length)spawn=spawn.map(s=>s-1/120).filter(s=>{if(s>0)return 1;const o=make(rnd(-.3,1.4),4,rnd(-1.4,.3));if(o.t.k===3)hello()});
}
function draw(dt){
  clock+=dt;const c=claw,L=len();sm.size=.24+Math.sin(clock*5)*.07;
  let n=0;for(const b of bits){if((b.t-=dt)<0)continue;b.vy-=9*dt;b.vx*=.985;b.vy=Math.max(b.vy,-2.4);b.x+=b.vx*dt;b.y+=b.vy*dt;b.z+=b.vz*dt;b.a+=dt*7;paper.setMatrixAt(n++,m4.compose(pv.set(b.x,b.y,b.z),qv.setFromEuler(ev.set(b.a,b.a*.7,b.a*.4)),one))}
  paper.count=n;paper.instanceMatrix.needsUpdate=true;
  if(tab===2){drawShop(dt);aimCam(dt);rd.render(shop,camera);return}
  if(tab===3){drawWh(dt);aimCam(dt);rd.render(whl,camera);return}
  if(tab===4){drawRoom(dt);aimCam(dt);rd.render(room,camera);return}
  if(tab===5){drawPin(dt);aimCam(dt);rd.render(pinS,camera);return}
  if(tab===6){drawPush(dt);aimCam(dt);rd.render(psh,camera);return}
  if(tab===8){paper.rotation.y=cam.az;draw8(dt);aimCam(dt);rd.render(b8,camera);return}
  if(tab===7)return;
  paper.rotation.y=cam.az;plate.rotation.y=disca;
  for(const t of toys){t.m.position.set(t.x,t.y-t.s*t.r*.5,t.z);const q=clamp(t.s,-.25,.3);t.m.scale.set(t.r*(1+q*.5),t.r*(1-q),t.r*(1+q*.5));const s=t.m.getObjectByName('sp');if(s)s.rotation.y=clock*1.2}
  bar.position.x=c.x;cart.position.set(c.x,RAIL-.02,c.z);rig.position.set(c.x,RAIL,c.z);rig.rotation.set(-c.az,0,c.ax);cable.scale.y=L;cable.position.y=-L/2;hub.position.y=-L;prongs.forEach((p,i)=>p.rotation.z=c.th[i]);
  const x=hx(),z=hz(),on=c.st==='idle'&&(mc?1:S.lv<2)&&!(c.x<CH+.2&&c.z>CZ-.2);aim.visible=on;ray.visible=on&&!mc&&S.lv===0;
  if(on){let y=0,q=0;for(const t of toys){const d=Math.hypot(t.x-x,t.z-z);if(d<t.r){const h=t.y+Math.sqrt(t.r*t.r-d*d);if(h>y){y=h;q=1-d/t.r}}}
    aim.position.set(x,y+.03,z);aim.material.color.set(!mc&&S.lv===0&&q>.62?'#00b894':'#fff');ray.material.color.copy(aim.material.color);const a=c.y-.35;ray.scale.y=a-y;ray.position.set(x,(a+y)/2,z)}
  const jx=(keys.r|0)-(keys.l|0)||joy.x,jy=(keys.u|0)-(keys.d|0)||joy.y;stick.rotation.set(-jy*.4+.2,0,-jx*.4);btn.position.y=-.68-(c.st==='idle'?0:.05);
  if(!hold){const r=$('joy').clientWidth*.2;$('nub').style.transform=`translate(${jx*r}px,${-jy*r}px)`}
  const rb=c.st!=='idle'||pit[mc]>=4;led.color.setHSL(rb?(clock*.6)%1:TH[mc].led,1,rb?.7:.76);
  aimCam(dt);rd.render(scene,camera);
}
function frame(n){
  const raw=(n-last)/1000||0,dt=Math.min(.05,raw);last=n;if(tab<2){acc+=dt;while(acc>=1/120){acc-=1/120;tick()}}
  draw(dt);
  slow=raw>.03&&raw<.3?slow+1:Math.max(0,slow-1);if(slow>40&&dpr>1){dpr=Math.max(1,dpr-.35);slow=0;size()}
  requestAnimationFrame(frame);
}
/* ================= Điều khiển ================= */
let hold=0;const J=$('joy');
const jm=e=>{const r=J.getBoundingClientRect(),m=r.width*.34;let x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2;const d=Math.hypot(x,y);if(d>m){x*=m/d;y*=m/d}$('nub').style.transform=`translate(${x}px,${y}px)`;const k=d<m*.1?0:1;joy.x=x/m*k;joy.y=-y/m*k};
J.onpointerdown=e=>{e.preventDefault();J.setPointerCapture(e.pointerId);hold=1;jm(e);beep(240,.05,'square',.025)};
J.onpointermove=e=>{if(hold)jm(e)};
const jo=()=>{hold=0;joy.x=joy.y=0};J.onpointerup=J.onpointercancel=J.onlostpointercapture=jo;J.oncontextmenu=e=>e.preventDefault();
let dg=null;const rc=new THREE.Raycaster();
cv.onpointerdown=e=>{if(dg)return;cv.setPointerCapture(e.pointerId);if(tab===4)roomDown(e);if(tab===6)pAim(e);dg=[e.clientX,e.clientY,e.pointerId]};
cv.onpointermove=e=>{if(!dg||dg[2]!==e.pointerId)return;if(tab===4){roomMove(e);return}if(tab===6){pAim(e);return}if(tab>1&&tab!==8)return;cam.ta=clamp(cam.ta-(e.clientX-dg[0])*.006,-1.45,1.45);cam.te=clamp(cam.te+(e.clientY-dg[1])*.005,.02,1.35);dg[0]=e.clientX;dg[1]=e.clientY;mark(-1)};
cv.onpointerup=e=>{if(!dg||dg[2]!==e.pointerId)return;if(tab===4)roomUp(e);else if(tab===2){const dx=e.clientX-dg[0];if(un)poke();else if(Math.abs(dx)>45)choose(sel+(dx<0?1:-1));else{rc.setFromCamera(new THREE.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),camera);const h=rc.intersectObjects(bx.filter(g=>g.visible),true)[0];if(h){let o=h.object;while(o.userData.i==null)o=o.parent;choose(o.userData.i)}}}dg=null};
cv.onpointercancel=()=>{dg=null;held=null;dragF=null};
$('nav').onclick=e=>{const b=e.target.closest('button');if(b)area(+b.dataset.t)};
$('vw').onclick=e=>{const b=e.target.closest('button');if(b){view(+b.dataset.v);if(e.detail)b.blur()}};
$('go').onclick=e=>{tab===8?go8():go();if(e.detail)$('go').blur()};$('nud').onclick=e=>{tab===8?nud8():nudge();if(e.detail)$('nud').blur()};
$('pv').onclick=()=>choose(sel-1);$('nx').onclick=()=>choose(sel+1);$('tr').onclick=()=>openTray(0);$('sl').onclick=()=>openTray(1);$('er').onclick=rates;$('pgs').onclick=e=>{const b=e.target.closest('button');if(b)choose(+b.dataset.c*6)};$('dp').onclick=()=>{const c=cost(BOX[sel]);if(S.dm<c)return;S.dm-=c;save();unbox()};$('tk').onclick=()=>{if(S.vk){S.vk--;unbox(9)}else if(S.vg){S.vg--;unbox(7)}else if(S.vx){S.vx--;unbox(2)}else if(S.ve){S.ve--;unbox()}};$('uo').onclick=poke;
const KM={ArrowLeft:'l',ArrowRight:'r',ArrowUp:'u',ArrowDown:'d',KeyA:'l',KeyD:'r',KeyW:'u',KeyS:'d'};
addEventListener('keydown',e=>{if(open()||e.ctrlKey||e.metaKey||e.altKey)return;const k=KM[e.code];
  if(tab===2){if(!un&&!e.repeat&&(k==='l'||k==='r')){e.preventDefault();choose(sel+(k==='r'?1:-1))}return}if(tab===5){if(e.code==='Space'&&!e.target.closest?.('button')){e.preventDefault();if(mg.st==='idle')mStart();else if(mg.st==='aim'&&!e.repeat)kp=1}return}
  if(tab===6){if(k){e.preventDefault();keys[k]=1}else if(e.code==='Space'&&!e.target.closest?.('button')){e.preventDefault();if(!e.repeat){holdD=1;autoT=.45;pDrop()}}return}if(tab>2&&tab!==8)return;
  if(k){e.preventDefault();keys[k]=1}else if(e.code==='Space'&&!e.target.closest?.('button')){e.preventDefault();if(!e.repeat)tab===8?go8():go()}else if(e.code==='KeyH'&&!e.repeat)tab===8?nud8():nudge();else if(/^[1-4]$/.test(e.key))view(e.key-1)});
let kp=0;addEventListener('keyup',e=>{if(e.code==='Space'){holdD=0;if(kp){kp=0;mFire(pull);pull=0;pK()}}const k=KM[e.code];if(k)keys[k]=0});
addEventListener('blur',()=>{for(const k in keys)keys[k]=0});
$('bs').onclick=()=>{shelf();$('ds').showModal()};$('bo').onclick=()=>$('do').showModal();
for(const d of document.querySelectorAll('dialog'))d.addEventListener('click',e=>{if(e.target===d&&e.offsetX<0||e.target.hasAttribute('data-x'))d.close()});
[0,1,2].forEach(i=>$('lv'+i).onchange=()=>{S.lv=i;save()});
$('mix').onclick=()=>{$('do').close();if(tab===8){nud=1;if(S.xu>=10&&CR&&CR.c.st==='idle'){S.xu-=10;save();nud8();CR.shake();nud=1;ui()}return}if(tab>1)return;if(claw.st!=='idle'){say('Đợi càng về chỗ rồi xáo nhé.');return}if(S.xu<10){say('Cần 10 xu để xáo thú.');return}S.xu-=10;save();ui();say('Lắc tủ, xáo hết lên!');for(const t of toys){t.px=t.x-rnd(-.06,.06);t.pz=t.z-rnd(-.06,.06);t.py=t.y-rnd(.05,.1)}beep(120,.3,'sawtooth',.05,60)};
$('neu').onclick=()=>{$('do').close();if(tab===8){if(b8S<2||CR.c.st!=='idle')return;if(S.xu<15){say('Cần 15 xu để đổi lứa hộp mới.');return}S.xu-=15;b8S=1;ui();say('Đang xếp lứa hộp mới...');fill8([]).then(()=>{b8S=2;save();ui();say(HI8())});return}if(claw.st!=='idle'){say('Đợi càng về chỗ rồi đổi thú nhé.');return}if(tab>1)return;if(S.xu<15){say('Cần 15 xu để đổi lứa thú mới.');return}S.xu-=15;save();ui();toys.forEach(drop);toys=[];fill(1.2);say('Một lứa thú mới vừa vào tủ!');tune([440,554,659]);hello()};
$('bk').onclick=()=>{$('do').close();save();$('vt').value=enc();$('vm').textContent=canSave?'Máy này đang tự lưu tốt.':'Trình duyệt này không cho lưu, nhớ chép mã lại nhé.';$('dv').showModal()};
$('vc').onclick=async()=>{const t=$('vt');t.select();try{await navigator.clipboard.writeText(t.value);$('vm').textContent='Đã chép mã. Dán vào Ghi chú để giữ nhé.'}catch(e){let k=false;try{k=document.execCommand('copy')}catch(_){}$('vm').textContent=k?'Đã chép mã. Dán vào Ghi chú để giữ nhé.':'Máy không cho chép tự động. Giữ vào ô mã rồi chọn Sao chép nhé.'}};
$('vl').onclick=()=>{let o;try{o=dec($('vt').value)}catch(e){}if(!o||typeof o!=='object'||o.xu==null){$('vm').textContent='Mã chưa đúng. Bạn dán lại đủ cả đoạn nhé.';return}S=clean(o);save();$('lv'+S.lv).checked=true;buildRoom();roomSync();ui();if(tab===2)shopUI();if(tab===3)wheelUI();kho8();$('dv').close();tune([523,659,784]);say('Đã nạp lại tiến trình!');$('rm').textContent='Đã nạp lại tiến trình!'};
$('snd').onclick=()=>{S.snd=!S.snd;save();ui();beep(660)};
let ask=0;$('rst').onclick=e=>{const b=e.target;if(!ask){ask=setTimeout(()=>{ask=0;b.textContent='Chơi lại từ đầu'},4000);b.textContent='Bấm lần nữa để xoá hết';return}
  clearTimeout(ask);ask=0;b.textContent='Chơi lại từ đầu';{const q=[S.lv,S.snd];S=clean({});[S.lv,S.snd]=q}buildRoom();roomSync();save();ui();if(tab===2)shopUI();if(tab===6)pUI();if(tab===5)mUI();kho8();$('do').close();say('Bắt đầu lại với 15 xu và kệ trống.')};

/* ================= Khởi động ================= */
(async()=>{
  const s=new THREE.Scene(),c=new THREE.PerspectiveCamera(24,1,.1,30),l=new THREE.DirectionalLight('#fff',1.5),all=[...T,...VIP,...FIG];s.environment=scene.environment;c.position.set(0,.55,8.1);c.lookAt(0,.3,0);l.position.set(-2,4,5);s.add(l,new THREE.HemisphereLight('#fff','#ffc9bb',.95));
  const m=new THREE.Mesh(bit,plush);m.rotation.set(.04,-.22,0);s.add(m);rd.setPixelRatio(1);cv.style.visibility='hidden';
  for(let i=0;i<all.length;i++){const t=all[i],b=new Khuon();if(t.k>5&&c.position.z<9){c.position.set(0,.65,9.3);c.lookAt(0,.42,0)}b.w=SH[t.sh];t.f(b);t.geo=b.done();m.geometry=t.geo;m.material=t.k>2?shiny:plush;rd.setSize(200,200,false);rd.render(s,c);t.im=document.createElement('canvas');t.im.width=t.im.height=200;t.im.getContext('2d').drawImage(cv,0,0);t.src=t.im.toDataURL();if(t.k>5){t.g={0:t.geo};t.ey=b.ey;t.th={0:t.src}}
    if(i%6===5){$('load').textContent=`Đang xếp thú vào tủ... ${i+1}/${all.length}`;await new Promise(r=>setTimeout(r))}}
  Object.assign(TH_,{s,c,m});buildShop();pinReady();drawWheel();await load();save();buildRoom();buildUI();roomSync();$('lv'+(S.lv|0)).checked=true;machine(0);lobby();kho8();ptsUI();ui();hello();area(7);const note=t=>{$('lbm').textContent=t;$('lbm').hidden=false};if(inApp)note('Bạn đang mở trong Zalo hoặc Facebook. Mở bằng Safari để tiến trình không bị mất nhé.');else if(!canSave)note('Trình duyệt đang chặn lưu. Thoát chế độ riêng tư, hoặc chép mã sao lưu trong Cài đặt nhé.');size();addEventListener('resize',size);$('load').remove();requestAnimationFrame(frame);
  /*T*/
})();
}
</script>
</body>
</html>
'''

st.iframe(GAME, height=900)
