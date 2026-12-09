# CH03 Lab Report: Recursion

## Test Results

```text
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf (FOUND!)
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
Found: /root/documents/taxes/2023.pdf
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
  -> entering: /root/music
    -> entering: /root/music/song1.mp3
    <- exiting: /root/music/song1.mp3
    -> entering: /root/music/song2.mp3
    <- exiting: /root/music/song2.mp3
    -> entering: /root/music/playlists
      -> entering: /root/music/playlists/workout.m3u
      <- exiting: /root/music/playlists/workout.m3u
    <- exiting: /root/music/playlists
  <- exiting: /root/music
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
Not found: None

----- Task 2: count_files -----
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: photo.jpg
  <- exiting: photo.jpg
  -> entering: documents
    -> entering: resume.docx
    <- exiting: resume.docx
    -> entering: cover_letter.docx
    <- exiting: cover_letter.docx
    -> entering: taxes
      -> entering: 2022.pdf
      <- exiting: 2022.pdf
      -> entering: 2023.pdf
      <- exiting: 2023.pdf
    <- exiting: taxes
  <- exiting: documents
  -> entering: music
    -> entering: song1.mp3
    <- exiting: song1.mp3
    -> entering: song2.mp3
    <- exiting: song2.mp3
    -> entering: playlists
      -> entering: workout.m3u
      <- exiting: workout.m3u
    <- exiting: playlists
  <- exiting: music
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total files: 9

----- Task 3: total_size -----
-> entering: root
  -> entering: readme.txt
  <- exiting: readme.txt
  -> entering: photo.jpg
  <- exiting: photo.jpg
  -> entering: documents
    -> entering: resume.docx
    <- exiting: resume.docx
    -> entering: cover_letter.docx
    <- exiting: cover_letter.docx
    -> entering: taxes
      -> entering: 2022.pdf
      <- exiting: 2022.pdf
      -> entering: 2023.pdf
      <- exiting: 2023.pdf
    <- exiting: taxes
  <- exiting: documents
  -> entering: music
    -> entering: song1.mp3
    <- exiting: song1.mp3
    -> entering: song2.mp3
    <- exiting: song2.mp3
    -> entering: playlists
      -> entering: workout.m3u
      <- exiting: workout.m3u
    <- exiting: playlists
  <- exiting: music
  -> entering: empty_folder
  <- exiting: empty_folder
<- exiting: root
Total size: 374

----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**

   Think of Russian nesting dolls. You open a box into a smaller box and then a smaller box until you reach your goal. Once you reach the smallest piece, you work your way back out and put everything together.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**

   The loop naturally runs zero times over an empty contents list, returning 0, so you don't get a special error code. If you stop early or throw an error on an empty folder like empty folder, you can miss valid files in the rest of the tree or crash a normal run.

3. **A folder nested 10,000 levels deep would crash your code. Why?**

   Because each call adds a new stack frame to memory, and Python has a limit. Depending on that limit, it will give you a recursion error when you exceed it. Going that deep piles up way too many active calls at once, so the program hits its limit and stops.
