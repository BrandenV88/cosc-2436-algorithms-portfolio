# CH05 Lab Report: Hash Tables

## Test Results

```text
Maggie's number: 555-1234
Looking up NotInBook: Not found
Tom -> Allowed to vote
Tom -> Already voted!
Lisa -> Allowed to vote
Sam -> Allowed to vote
Lisa -> Already voted!
Tom -> Already voted!
Total duplicate vote attempts: 3
MISS: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/about
Contents of http://site.test/about
HIT: http://site.test/home
Contents of http://site.test/home
MISS: http://site.test/contact
Contents of http://site.test/contact
HIT: http://site.test/home
Contents of http://site.test/home
apple -> 10
avocado -> 20
missing_key -> None
Load factor: 0.6
Simple hash -> collisions: 6 longest chain: 3
Bad hash -> collisions: 8 longest chain: 4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**

   You hand over your coat and get a numbered ticket. Later, the ticket tells them exactly where your coat is so they don't search the whole room. The rule that turns you into a number is the hash function.Because you already know the spot to check, you grab your coat right away instead of walking down every rack.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**

   Lookups are fast when items are spread out evenly. When they are not, you have to dig through them one by one. A bad number rule or a table that's too full causes this. In your test, the bad hash piled items up into a longest chain of 4 instead of keeping things spread out with a 0.6 load factor.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**

   Websites load faster the second time because your browser saved them, which is the idea of `get page`. Streaming and map apps do something similar when they keep recent songs or map tiles nearby so you don't wait on a slow connection every time.
