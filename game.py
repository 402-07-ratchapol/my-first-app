import math
import random
import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="เกมคำนวณพื้นที่เรขาคณิต", page_icon="📐", layout="wide")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#eef6ff,#f8f2ff);}
.block-container {padding-top: 1.5rem;}
.panel {background:white;border:1px solid #dce7f5;border-radius:18px;padding:18px;}
div[data-testid="stMetric"] {background:white;border:1px solid #dce7f5;padding:12px;border-radius:14px;}
</style>
""", unsafe_allow_html=True)

st.title("📐 เกมคำนวณพื้นที่รูปทรงเรขาคณิต")
st.write("เลือกสูตร คำนวณคำตอบ แข่งขันกับเวลา และสะสมคะแนน")
st.caption("เกมมีทั้งหมด 10 ข้อ ข้อละ 24 วินาที มีหัวใจ 3 ดวง")

FORMULAS = [
    "พื้นที่ = ½ × ฐาน × สูง",
    "พื้นที่ = ด้าน × ด้าน",
    "พื้นที่ = กว้าง × ยาว",
    "พื้นที่ = ½ × (ผลบวกด้านคู่ขนาน) × สูง",
    "พื้นที่ = ½ × เส้นทแยงมุมเส้นที่ 1 × เส้นทแยงมุมเส้นที่ 2",
    "พื้นที่ = π × รัศมี × รัศมี",
]
SHAPES = {
    "สามเหลี่ยม": "🔺",
    "สี่เหลี่ยมจัตุรัส": "🟦",
    "สี่เหลี่ยมผืนผ้า": "▭",
    "สี่เหลี่ยมคางหมู": "⏢",
    "ขนมเปียกปูน": "◇",
    "วงกลม": "⚪",
}

def make_question():
    shape = random.choice(list(SHAPES))
    if shape == "สามเหลี่ยม":
        b, h = random.randint(4, 15), random.randint(3, 12)
        area = b*h/2
        return dict(shape=shape, data=f"ฐาน {b} ซม. และความสูง {h} ซม.",
                    area=area, formula=FORMULAS[0],
                    work=f"พื้นที่ = ½ × ฐาน × สูง\\nแทนค่า = ½ × {b} × {h}\\nคำตอบ = {area:g} ตารางเซนติเมตร")
    if shape == "สี่เหลี่ยมจัตุรัส":
        s = random.randint(3, 12)
        return dict(shape=shape, data=f"ด้านยาว {s} ซม.",
                    area=s*s, formula=FORMULAS[1],
                    work=f"พื้นที่ = ด้าน × ด้าน\\nแทนค่า = {s} × {s}\\nคำตอบ = {s*s} ตารางเซนติเมตร")
    if shape == "สี่เหลี่ยมผืนผ้า":
        w, h = random.randint(3, 12), random.randint(4, 15)
        return dict(shape=shape, data=f"ความกว้าง {w} ซม. และความยาว {h} ซม.",
                    area=w*h, formula=FORMULAS[2],
                    work=f"พื้นที่ = กว้าง × ยาว\\nแทนค่า = {w} × {h}\\nคำตอบ = {w*h} ตารางเซนติเมตร")
    if shape == "สี่เหลี่ยมคางหมู":
        a, b, h = random.randint(4, 12), random.randint(5, 14), random.randint(3, 10)
        area = (a+b)*h/2
        return dict(shape=shape, data=f"ด้านคู่ขนานยาว {a} และ {b} ซม. ความสูง {h} ซม.",
                    area=area, formula=FORMULAS[3],
                    work=f"พื้นที่ = ½ × (ผลบวกด้านคู่ขนาน) × สูง\\nแทนค่า = ½ × ({a} + {b}) × {h}\\nคำตอบ = {area:g} ตารางเซนติเมตร")
    if shape == "ขนมเปียกปูน":
        d1, d2 = random.randint(4, 14), random.randint(4, 12)
        area = d1*d2/2
        return dict(shape=shape, data=f"เส้นทแยงมุมเส้นที่ 1 ยาว {d1} ซม. และเส้นที่ 2 ยาว {d2} ซม.",
                    area=area, formula=FORMULAS[4],
                    work=f"พื้นที่ = ½ × เส้นทแยงมุมเส้นที่ 1 × เส้นทแยงมุมเส้นที่ 2\\nแทนค่า = ½ × {d1} × {d2}\\nคำตอบ = {area:g} ตารางเซนติเมตร")
    r = random.randint(2, 10)
    area = round(3.14*r*r, 2)
    return dict(shape=shape, data=f"รัศมี {r} ซม. (กำหนดให้ π = 3.14)",
                area=area, formula=FORMULAS[5],
                work=f"พื้นที่ = π × รัศมี × รัศมี\\nแทนค่า = 3.14 × {r} × {r}\\nคำตอบ = {area:.2f} ตารางเซนติเมตร")

def init_game():
    st.session_state.player = st.session_state.get("player_input", "ผู้เล่น")
    st.session_state.score = 0
    st.session_state.hearts = 3
    st.session_state.q_no = 1
    st.session_state.total_questions = 10
    st.session_state.history = []
    st.session_state.leaderboard = st.session_state.get("leaderboard", [])
    st.session_state.game_over = False
    start_question()

def start_question():
    st.session_state.question = make_question()
    st.session_state.start_time = time.time()
    st.session_state.answered = False
    st.session_state.feedback = None
    st.session_state.hint_used = False

if "leaderboard" not in st.session_state:
    st.session_state.leaderboard = []
if "question" not in st.session_state:
    st.session_state.player_input = "ผู้เล่น"
    init_game()

# Sidebar: player name and game rules
with st.sidebar:
    st.header("👤 ผู้เล่น")
    st.text_input("ชื่อผู้เล่น", key="player_input")
    st.markdown("---")
    st.subheader("📘 กติกา")
    st.write("• มีโจทย์ทั้งหมด 10 ข้อ")
    st.write("• แต่ละข้อมีเวลา 24 วินาที")
    st.write("• เริ่มต้นมีหัวใจ 3 ดวง")
    st.write("• ตอบถูกได้ 100 คะแนน")
    st.write("• ใช้คำใบ้หัก 10 คะแนน")
    st.write("• ตอบผิดหรือหมดเวลาหัก 1 หัวใจ")

# Countdown and timeout
if not st.session_state.game_over and not st.session_state.answered:
    st_autorefresh(interval=1000, key="timer_refresh")
    seconds_left = max(0, 24 - int(time.time() - st.session_state.start_time))
    if seconds_left == 0:
        st.session_state.answered = True
        st.session_state.hearts = max(0, st.session_state.hearts - 1)
        st.session_state.feedback = "timeout"
        st.session_state.history.append({
            "ข้อ": st.session_state.q_no, "รูปทรง": st.session_state.question["shape"],
            "ผล": "หมดเวลา", "คะแนน": 0
        })
        if st.session_state.hearts == 0 or st.session_state.q_no >= st.session_state.total_questions:
            st.session_state.game_over = True
        st.rerun()
else:
    seconds_left = 0

# Status row
m1, m2, m3, m4 = st.columns(4)
m1.metric("⭐ คะแนนสะสม", st.session_state.score)
m2.metric("❤️ หัวใจ", "❤️"*st.session_state.hearts + "🖤"*(3-st.session_state.hearts))
m3.metric("📝 ข้อที่", f'{min(st.session_state.q_no,10)} / 10')
m4.metric("⏱️ เวลาที่เหลือ", f"{seconds_left} วินาที" if not st.session_state.answered else "หยุดแล้ว")

if not st.session_state.game_over:
    q = st.session_state.question
    col1, col2, col3 = st.columns([1,1.15,1.15], gap="medium")

    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("🎯 1. โจทย์ประจำวัน")
        st.markdown(f"<h1 style='text-align:center;font-size:76px'>{SHAPES[q['shape']]}</h1>", unsafe_allow_html=True)
        st.markdown(f"### {q['shape']}")
        st.write("**กำหนดข้อมูล:**")
        st.info(q["data"])
        st.write("จงหาพื้นที่ของรูปทรงนี้")
        st.markdown("</div>", unsafe_allow_html=True)
            
    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("🧮 2. ตอบคำถาม")
        with st.form("answer_form", clear_on_submit=False):
            formula = st.selectbox("ขั้นที่ 1: เลือกสูตรคำนวณ", FORMULAS,
                                   index=None, placeholder="เลือกสูตรที่คิดว่าถูกต้อง")
            answer = st.number_input("ขั้นที่ 2: กรอกคำตอบ (ตารางเซนติเมตร)",
                                     min_value=0.0, step=0.1, format="%.2f")
            submit = st.form_submit_button("🚀 ส่งคำตอบ", use_container_width=True,
                                           disabled=st.session_state.answered)
        if submit:
            st.session_state.answered = True
            is_correct = formula == q["formula"] and abs(answer-q["area"]) < 0.02
            if is_correct:
                st.session_state.score += 100
                st.session_state.feedback = "correct"
                result = "ถูกต้อง"
                points = 100
            else:
                st.session_state.hearts = max(0, st.session_state.hearts-1)
                st.session_state.feedback = "wrong"
                result = "ไม่ถูกต้อง"
                points = 0
            st.session_state.history.append({
                "ข้อ": st.session_state.q_no, "รูปทรง": q["shape"],
                "ผล": result, "คะแนน": points
            })
            if st.session_state.hearts == 0 or st.session_state.q_no >= st.session_state.total_questions:
                st.session_state.game_over = True
            st.rerun()

        if st.button("💡 ขอคำใบ้ (-10 คะแนน)", disabled=st.session_state.answered or st.session_state.hint_used):
            st.session_state.score = max(0, st.session_state.score-10)
            st.session_state.hint_used = True
            st.rerun()
        if st.session_state.hint_used:
            st.warning("คำใบ้: " + q["formula"])
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("🏆 3. ผลลัพธ์และวิธีทำ")
        if st.session_state.feedback == "correct":
            st.success("✅ ตอบถูก! ได้รับ +100 คะแนน")
        elif st.session_state.feedback == "wrong":
            st.error("❌ ตอบผิด! หัก 1 หัวใจ")
        elif st.session_state.feedback == "timeout":
            st.warning("⏰ หมดเวลา! หัก 1 หัวใจ")
        else:
            st.info("ส่งคำตอบเพื่อดูผลตรวจสอบ")
        if st.session_state.answered:
            st.markdown("**สูตรที่ใช้**")
            st.write(q["formula"])
            st.markdown("**วิธีทำ**")
            st.text(q["work"])
        st.markdown("</div>", unsafe_allow_html=True)

    if st.session_state.answered and not st.session_state.game_over:
        if st.button("➡️ ทำโจทย์ข้อต่อไป", type="primary", use_container_width=True):
            st.session_state.q_no += 1
            start_question()
            st.rerun()

# End game and leaderboard
if st.session_state.game_over:
    st.balloons()
    st.success("🎉 เกมสิ้นสุดแล้ว! สรุปผลการเล่น")
    st.subheader(f"คะแนนรวมของ {st.session_state.player}: {st.session_state.score} คะแนน")
    st.write(f"ตอบไปทั้งหมด {len(st.session_state.history)} ข้อ | หัวใจคงเหลือ {st.session_state.hearts} ดวง")
    entry = {"ผู้เล่น": st.session_state.player, "คะแนน": st.session_state.score}
    if not st.session_state.get("saved_to_board", False):
        st.session_state.leaderboard.append(entry)
        st.session_state.leaderboard.sort(key=lambda x: x["คะแนน"], reverse=True)
        st.session_state.leaderboard = st.session_state.leaderboard[:10]
        st.session_state.saved_to_board = True

    st.subheader("🏅 ตารางคะแนน / อันดับผู้เล่น")
    st.table([{"อันดับ": i+1, **row} for i, row in enumerate(st.session_state.leaderboard)])
    with st.expander("ดูประวัติการตอบ"):
        st.table(st.session_state.history)

if st.button("🔄 เริ่มเกมใหม่", use_container_width=True):
    board = st.session_state.leaderboard
    player = st.session_state.get("player_input", "ผู้เล่น")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.leaderboard = board
    st.session_state.player_input = player
    init_game()
    st.rerun()
