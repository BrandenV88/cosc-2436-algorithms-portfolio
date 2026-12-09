# CH06 Lab Report: Breadth-First Search

## Test Results

```text
True
True
2
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**

   Imagine asking a friend for a mechanic. You go to each friend, and they say no until you find one who knows a mechanic. It's just like a queue: the line of people waiting to be asked. New people go in the back, and the next person to ask comes from the front. Checking everyone nearby first means you don't go digging deep down one path before checking the folks right next to you.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**

   Jeff knows Bob and Bob knows Jeff. You ask Jeff, then Bob, then Jeff again, then Bob again, and you never stop. The searched set is a list of people you've already asked, so you don't ask them twice. Without tracking who you already checked, the search gets stuck going in circles instead of moving on to new people.

3. **Where does this show up in real software?**

   Any social network, like Facebook, X, and many more. Navigation apps and network tools also use it to find the fewest hops or steps between two points.
