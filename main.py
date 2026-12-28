import sys
# Sliding 15-puzzle: output minimum moves per board.
# Input: all ints; either T then T*16 tiles, or just multiples of 16. 0 = blank.
sys.setrecursionlimit(1000000)
GOAL = tuple(list(range(1,16))+[0])
# manhattan distance table tile->pos
MD = [[0]*16 for _ in range(16)]
for t in range(1,16):
    gr,gc = divmod(t-1,4)
    for p in range(16):
        r,c = divmod(p,4); MD[t][p]=abs(r-gr)+abs(c-gc)
def heuristic(b):
    h=sum(MD[t][i] for i,t in enumerate(b) if t)
    # linear conflicts rows+cols
    for r in range(4):
        tiles=[b[r*4+c] for c in range(4) if b[r*4+c] and (b[r*4+c]-1)//4==r]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i]>tiles[j]: h+=2
    for c in range(4):
        tiles=[b[r*4+c] for r in range(4) if b[r*4+c] and (b[r*4+c]-1)%4==c]
        for i in range(len(tiles)):
            for j in range(i+1,len(tiles)):
                if tiles[i]>tiles[j]: h+=2
    return h
def solve(board):
    b=list(board)
    if tuple(b)==GOAL: return 0
    # solvability check
    inv=sum(1 for i in range(16) for j in range(i+1,16) if b[i] and b[j] and b[i]>b[j])
    blank_row_from_bottom=4-(b.index(0)//4)
    if (inv+blank_row_from_bottom)%2==0: return -1
    bound=heuristic(b)
    path=[b.index(0)]
    while True:
        found=[None]; next_bound=[10**9]
        def dfs(g,h,blank,prev):
            f=g+h
            if f>bound:
                if f<next_bound[0]: next_bound[0]=f
                return False
            if h==0:
                found[0]=g; return True
            r,c=divmod(blank,4)
            cands=[]
            for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
                nr,nc=r+dr,c+dc
                if 0<=nr<4 and 0<=nc<4:
                    np=nr*4+nc
                    if np==prev: continue
                    tile=b[np]
                    nh=h-MD[tile][np]+MD[tile][blank]
                    cands.append((nh,np))
            cands.sort()
            for nh,np in cands:
                tile=b[np]; b[blank],b[np]=tile,0
                # recompute exact h occasionally for linear conflict benefit on shallow nodes
                hh=heuristic(b) if g<12 else nh
                if dfs(g+1,hh,np,blank): return True
                b[blank],b[np]=0,tile
            return False
        if dfs(0,bound,path[0],-1): return found[0]
        bound=next_bound[0]
def main():
    data=list(map(int,sys.stdin.buffer.read().split()))
    if not data: return
    boards=[]
    if len(data)>=17 and data[0]*16==len(data)-1:
        n=data[0]; vals=data[1:]
    else:
        vals=data; n=len(vals)//16
    for i in range(n):
        boards.append(vals[i*16:(i+1)*16])
    print("\n".join(str(solve(b)) for b in boards))
if __name__=="__main__": main()
