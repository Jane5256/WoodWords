{\rtf1\ansi\ansicpg936\cocoartf2867
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import streamlit as st\
import random\
import time\
\
# --- 1. \uc0\u39044 \u32622  PET \u21475 \u35821 \u39064 \u24211  (\u27169 \u25311 \u25968 \u25454 ) ---\
QUESTION_BANK = \{\
    "Part 1": [\
        \{"q": "What do you enjoy doing in your free time?", "hint": "Hobbies, Sports, Reading", "sample": "I really enjoy playing basketball with my friends because it keeps me fit and social."\},\
        \{"q": "Tell us about your English teacher.", "hint": "Name, Personality, Teaching style", "sample": "My English teacher is very kind and patient. She always helps me when I don't understand grammar."\},\
        \{"q": "Where did you go for your last holiday?", "hint": "Place, Activities, Feelings", "sample": "I went to the seaside with my family. We swam in the ocean and ate delicious seafood."\}\
    ],\
    "Part 2": [\
        \{"q": "Describe this picture (A family having a picnic).", "img": "picnic.jpg", "hint": "Who, Where, What doing, Weather", "sample": "In the picture, I can see a family sitting on the grass. It looks like a sunny day. They are eating sandwiches and smiling..."\},\
        \{"q": "Describe this picture (People playing football).", "img": "football.jpg", "hint": "Action, Clothes, Background", "sample": "This photo shows a group of teenagers playing football in a park. The boy in the red shirt is kicking the ball..."\}\
    ],\
    # ... Part 3 & 4 \uc0\u21487 \u32487 \u32493 \u25193 \u23637 \
\}\
\
# [...](asc_slot://start-slot-1)--- 2. AI \uc0\u35780 \u20998 \u27169 \u25311 \u20989 \u25968  ---\
def ai_score_response(user_input):\
    """\
    \uc0\u22312 \u23454 \u38469 \u24212 \u29992 \u20013 \u65292 \u36825 \u37324 \u20250 \u35843 \u29992  OpenAI/Gemini API \u36827 \u34892 \u30495 \u23454 \u35780 \u20998 \u12290 \
    \uc0\u27492 \u22788 \u20165 \u20026 \u27169 \u25311 \u36923 \u36753 \u12290 \
    """\
    word_count = len(user_input.split())\
    if word_count < 5:\
        return 2, "\uc0\u22238 \u31572 \u22826 \u30701 \u20102 \u65292 \u23581 \u35797 \u22810 \u35828 \u19968 \u28857 \u32454 \u33410 \u12290 "\
    elif word_count < 15:\
        return 3, "\uc0\u19981 \u38169 \u30340 \u23581 \u35797 \u65281 \u27880 \u24847 \u20351 \u29992 \u36830 \u35789 \u65288 \u22914  because, but\u65289 \u26469 \u25193 \u23637 \u21477 \u23376 \u12290 "\
    else:\
        return 5, "\uc0\u38750 \u24120 \u26834 \u65281 \u35789 \u27719 \u20016 \u23500 \u65292 \u35821 \u27861 \u32467 \u26500 \u23436 \u25972 \u12290 "\
\
# [...](asc_slot://start-slot-3)--- 3. \uc0\u30028 \u38754 \u26500 \u24314  (Streamlit) ---\
st.set_page_config(page_title="PET Pal - \uc0\u21475 \u35821 \u32451 \u20064 ", page_icon="\u55358 \u56732 ")\
\
st.title("\uc0\u55358 \u56732  PET Pal \u21475 \u35821 \u32451 \u20064 ")\
st.markdown("\uc0\u20687 \u29609 \u28216 \u25103 \u19968 \u26679 \u32451 \u20064  PET \u21475 \u35821 \u65281 ")\
\
# \uc0\u20391 \u36793 \u26639 \u65306 \u27169 \u24335 \u36873 \u25321 \
mode = st.sidebar.radio("\uc0\u36873 \u25321 \u27169 \u24335 ", ["\u55357 \u57314  \u32451 \u20064 \u27169 \u24335 ", "\u55357 \u56628  \u27169 \u25311 \u32771 \u35797 "])\
\
if mode == "\uc0\u55357 \u57314  \u32451 \u20064 \u27169 \u24335 ":\
    st.header("\uc0\u32451 \u20064 \u27169 \u24335 : \u38024 \u23545 \u24615 \u35757 \u32451 ")\
    part = st.selectbox("\uc0\u36873 \u25321 \u32771 \u35797 \u37096 \u20998 ", ["Part 1: \u20010 \u20154 \u38382 \u31572 ", "Part 2: \u30475 \u22270 \u35828 \u35805 "])\
    \
    # \uc0\u33719 \u21462 \u39064 \u30446 \
    q_type = part.split(":")[0]\
    if "question_index" not in st.session_state:\
        st.session_state.question_index = 0\
        \
    questions = QUESTION_BANK[q_type]\
    current_q = questions[st.session_state.question_index]\
\
    # \uc0\u26174 \u31034 \u39064 \u30446 \
    st.info(f"\uc0\u55357 \u56803 \u65039  **Question:** \{current_q['q']\}")\
    \
    # \uc0\u20132 \u20114 \u21306 \u22495 \
    user_answer = st.text_area("\uc0\u20320 \u30340 \u22238 \u31572  (\u25903 \u25345 \u35821 \u38899 \u36755 \u20837 \u36716 \u25991 \u23383 ):", height=100)\
    \
    col1, col2, col3 = st.columns(3)\
    \
    with col1:\
        if st.button("\uc0\u55357 \u56481 \u21738 \u24597 \u19968 \u28857 \u25552 \u31034 "):\
            st.warning(f"\uc0\u20851 \u38190 \u35789 \u25552 \u31034 : \{current_q['hint']\}")\
            \
    with col2:\
        if st.button("\uc0\u55357 \u56541  \u26597 \u30475 \u33539 \u25991 "):\
            st.success(f"\uc0\u33539 \u25991 : \{current_q['sample']\}")\
            \
    with col3:\
        if st.button("\uc0\u55356 \u57266  \u25442 \u19968 \u39064 "):\
            st.session_state.question_index = random.randint(0, len(questions)-1)\
            st.rerun()\
\
    # \uc0\u25171 \u20998 \
    if user_answer:\
        st.markdown("---")\
        score, feedback = ai_score_response(user_answer)\
        st.subheader("AI \uc0\u32769 \u24072 \u28857 \u35780 :")\
        st.write(f"\uc0\u35780 \u20998 : \{'\u11088 ' * score\}")\
        st.caption(feedback)\
\
elif mode == "\uc0\u55357 \u56628  \u27169 \u25311 \u32771 \u35797 ":\
    st.header("\uc0\u27169 \u25311 \u32771 \u35797 : \u20840 \u30495 \u27169 \u25311 ")\
    st.markdown("\uc0\u9888 \u65039  \u27492 \u27169 \u24335 \u19979 \u26080 \u25552 \u31034 \u65292 \u26080 \u33539 \u25991 \u12290 ")\
    \
    if st.button("\uc0\u24320 \u22987 \u32771 \u35797  (Start Exam)"):\
        with st.spinner("\uc0\u27491 \u22312 \u29983 \u25104 \u32771 \u39064 ..."):\
            time.sleep(1)\
        \
        # \uc0\u27169 \u25311 \u20986 \u19968 \u22871 \u39064 \
        exam_q1 = random.choice(QUESTION_BANK["Part 1"])\
        exam_q2 = random.choice(QUESTION_BANK["Part 2"])\
        \
        st.markdown("### Part 1: Interview")\
        st.write(f"**Examiner:** \{exam_q1['q']\}")\
        ans1 = st.text_input("\uc0\u22238 \u31572  Part 1:", key="exam1")\
        \
        st.markdown("---")\
        st.markdown("### Part 2: Photo Description")\
        st.write(f"**Examiner:** \{exam_q2['q']\}")\
        ans2 = st.text_area("\uc0\u22238 \u31572  Part 2:", key="exam2")\
        \
        if ans1 and ans2:\
            st.success("\uc0\u32771 \u35797 \u32467 \u26463 \u65281 \u28857 \u20987 \u19979 \u26041 \u26597 \u30475 \u25253 \u21578 \u12290 ")\
            if st.button("\uc0\u29983 \u25104 \u25104 \u32489 \u21333 "):\
                st.balloons()\
                st.metric(label="\uc0\u39044 \u35745 \u24471 \u20998 ", value="Pass with Merit", delta="Top 20%")\
                st.write("\uc0\u24314 \u35758 \u65306 Part 2 \u30340 \u25551 \u36848 \u21487 \u20197 \u26356 \u22810 \u22320 \u28041 \u21450 \u22270 \u29255 \u32972 \u26223 \u32454 \u33410 \u12290 ")\
\
# [...](asc_slot://start-slot-5)\uc0\u24213 \u37096 \
st.markdown("---")\
st.caption("Generated by Gemini Business Agent \uc0\u10024 ")\
}
