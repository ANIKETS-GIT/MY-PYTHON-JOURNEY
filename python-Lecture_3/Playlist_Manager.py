# 2. Playlist Manager

# Start with this list:

# python
# playlist = ["Song A", "Song B", "Song C", "Song D", "Song E"]

# Do these steps:

# Print the first song and the last song (use indexing).
# Print the middle three songs (use slicing).
# Create reversed_playlist by copying the list with playlist[:] and then calling reverse() on the copy.
# Print both playlist and reversed_playlist.

playlist = ["Song A", "Song B", "Song C", "Song D", "Song E"]

print(playlist[0])
print(playlist[4])

print(playlist[1:4])

reversed_playlist = playlist.copy()

reversed_playlist.reverse()

print(playlist)

print(reversed_playlist)







