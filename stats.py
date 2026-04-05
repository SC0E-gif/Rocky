import streamlit as st
import time

plays = [
    dict(name="rock", beats_rock=False, beats_paper=False, beats_scissors=True),
    dict(name="paper", beats_rock=True, beats_paper=False, beats_scissors=False),
    dict(name="scissors", beats_rock=False, beats_paper=True, beats_scissors=False)
]

def get_rocky_play(player_play, p3, p4, p5, p6):
    rocky_play = None
    for play in plays:
        if play[f"beats_{player_play["name"]}"]:
            rocky_play = play
    p3.write("I choose...")
    p4.title(f"{rocky_play["name"].upper()}!")
    rps_result(rocky_play, player_play, p3, p4, p5, p6)

def rps_result(rocky_play, player_play, p3, p4, p5, p6):
    if player_play[f"beats_{rocky_play["name"]}"]:
        p5.write(f"{player_play['name'].upper()} beats {rocky_play['name'].upper()}...")
        p6.title("You win!")
        st.session_state.player_wins += 1
    elif rocky_play[f"beats_{player_play["name"]}"]:
        p5.write(f"{rocky_play['name'].upper()} beats {player_play['name'].upper()}...")
        p6.title("You lose!")
        st.session_state.rocky_wins +=1
    else:
        p5.write(f"{player_play['name'].upper()} doesn't beat {rocky_play['name'].upper()}...")
        p6.title("Play Again!")
    clear_result(p3, p4, p5, p6)

def clear_result(p3, p4, p5, p6):
    time.sleep(2)
    p3.empty()
    p4.empty()
    p5.empty()
    p6.empty()





