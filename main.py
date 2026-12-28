import os
os.makedirs('/output', exist_ok=True)
note = "READ THIS FIRST — You have no memory of earlier sessions; do not pretend otherwise. GOAL: finish the one task named in the newest user message, nothing extra. STATE: write here, before acting, what is done, what is verified, and what is still unknown; trust files/output over recollection. NEXT ACTION: do the smallest check that can prove or kill your current assumption, then act once. DO NOT REDO: anything marked done+verified below. STOP AND ASK before spending money, signing, deleting, or sending anything externally. BEFORE FINISHING: re-read the goal, show evidence, and update this note with the new state and next action."
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(note)
