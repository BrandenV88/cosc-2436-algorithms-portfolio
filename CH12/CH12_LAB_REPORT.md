# CH12 Lab Report: K-Nearest Neighbors

## Test Results

```text
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
k=1 -> dog
k=3 -> cat
k=15 -> dog
standard
premium
likes
4.666666666666667
4.666666666666667
```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**

   To guess something about a new thing, you look at the few things most like it that you already know about. Then you go with what most of them say. It's like asking your closest friends if a movie is good, since people similar to you usually like similar stuff.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**

   The k = 1 classmate only listens to one neighbor, so a single bad data point (like our mislabeled dog) can ruin the answer. The k = 15 classmate listens to everyone, so it just picks whichever group is biggest and ignores what's actually nearby. A middle value like k = 3 worked best because it's big enough to ignore one mistake but still stays local.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**

   Each movie you rate becomes a number, so your ratings together turn you into a point on a graph. People with similar ratings land close to you, so the system finds your nearest neighbors. Then it averages how they rated a movie you haven't seen to predict what you'd give it.
