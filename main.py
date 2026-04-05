import streamlit as st

from stats import plays, get_rocky_play


def main():
    st.title("I am Rocky, the unbeatable RPS Robot!")
    if "player_wins" not in st.session_state:
        st.session_state.player_wins = 0
    if "rocky_wins" not in st.session_state:
        st.session_state.rocky_wins = 0
    #p1-6 = placeholders
    p1 = st.empty()
    p2 = st.empty()
    p3 = st.empty()
    p4 = st.empty()
    p5 = st.empty()
    p6 = st.empty()
    p1.subheader(f"Rocky's Wins: {st.session_state.rocky_wins}")
    p2.subheader(f"Your Wins: {st.session_state.player_wins}")
    if st.button("ROCK"):
        get_rocky_play(plays[0], p3, p4, p5, p6)
    if st.button("PAPER"):
        get_rocky_play(plays[1], p3, p4, p5, p6)
    if st.button("SCISSORS"):
        get_rocky_play(plays[2], p3, p4, p5, p6)
    p1.subheader(f"Rocky's Wins: {st.session_state.rocky_wins}")
    p2.subheader(f"Your Wins: {st.session_state.player_wins}")


main()
