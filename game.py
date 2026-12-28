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
