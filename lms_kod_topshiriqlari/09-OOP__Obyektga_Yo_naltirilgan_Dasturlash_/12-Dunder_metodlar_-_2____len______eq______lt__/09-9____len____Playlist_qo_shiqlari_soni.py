import sys
class Playlist:
    def __init__(self, songs): self.songs = songs
    def __len__(self): return len(self.songs)
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines()]
    n=int(lines[0])
    if n<0: raise ValueError
    songs=lines[1:1+n]
    if len(songs)!=n or any(not s for s in songs): raise ValueError
    print(len(Playlist(songs)))
except (ValueError, IndexError): print('BAD')
