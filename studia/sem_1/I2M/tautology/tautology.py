P = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
Q = [1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0]
R = [1,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0]
S = [1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0]
T = [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0]
notP = []
notR = []
notPandQ = []
RthenP = []
notRthenS = []
SthenT = []
left = []
result = []

for value in P:
    if value == 1:
        notP.append(0)
    else:
        notP.append(1)

for value in R:
    if value == 1:
        notR.append(0)
    else:
        notR.append(1)

for i in range(32):

    if notP[i] == 1 and Q[i] == 1:
        notPandQ.append(1)
    else:
        notPandQ.append(0)

    if R[i] == 1 and P[i] == 0:
        RthenP.append(0)
    else:
        RthenP.append(1)

    if notR[i] == 1 and S[i] == 0:
        notRthenS.append(0)
    else:
        notRthenS.append(1)

    if S[i] == 1 and T[i] == 0:
        SthenT.append(0)
    else:
        SthenT.append(1)

for i in range(32):
    if notPandQ[i] == 1 and RthenP[i] == 1 and notRthenS[i] == 1 and SthenT[i] == 1:
        left.append(1)
    else:
        left.append(0)
    
for i in range(32):
    if left[i] == 1 and T[i] == 0:
        result.append(0)
    else:
        result.append(1)

'''for i in range(32):

if P == xP and Q == xQ and R == xR and S == xS and T == xT:
    print(True)'''

print("P  Q  R  S  T ~P ~R ~P&Q R->P ~R->S S->T result")
for i in range(32):
    print(f'{P[i]}  {Q[i]}  {R[i]}  {S[i]}  {T[i]}  {notP[i]}  {notR[i]}   {notPandQ[i]}   {RthenP[i]}     {notRthenS[i]}     {SthenT[i]}     {result[i]}')

tautology = True
contradiction = True

for value in result:
    if value == 0:
        tautology = False
    if value == 1:
        contradiction = False

if tautology:
    print("\nTAUTOLOGY\n")
elif contradiction:
    print("\nCONTRADICTION\n")
else:
    print("\nIt's not a tautology or a contradiction\n")