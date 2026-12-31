import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); total=0; cnt=0; processed=0
for x in lines[1:1+n]:
    try: v=int(x.strip())
    except ValueError: pass
    else: total+=v; cnt+=1
    finally: processed+=1
print(processed); print(total//cnt if cnt else 'empty')
