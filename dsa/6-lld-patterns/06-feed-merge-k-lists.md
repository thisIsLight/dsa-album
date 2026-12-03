# 6.6 Twitter-Style Feed (merge K sorted lists)
Status: `new`
Structures: [PriorityQueue](../1-java-toolkit/11-priorityqueue.md), [Heap patterns](../3-algorithms/22-heap-patterns.md)

## Prompt
Users post tweets with timestamps and follow other users. `getNewsFeed(userId)` returns the 10 most recent tweets from the user and followees.

## Visual
```
Each user's tweets: a list sorted by time (newest last)
Max-heap over the newest tweet of each followed user:
  pop newest → add to feed → push that user's next-older tweet
Stop after 10 items.
```

## Java template
```java
class Twitter {
    private int time = 0;
    private final Map<Integer, List<int[]>> tweets = new HashMap<>();   // {time, tweetId}
    private final Map<Integer, Set<Integer>> follows = new HashMap<>();

    void postTweet(int userId, int tweetId) {
        tweets.computeIfAbsent(userId, u -> new ArrayList<>()).add(new int[]{time++, tweetId});
    }

    void follow(int a, int b) {
        if (a != b) follows.computeIfAbsent(a, x -> new HashSet<>()).add(b);
    }

    void unfollow(int a, int b) {
        Set<Integer> s = follows.get(a);
        if (s != null) s.remove(b);
    }

    List<Integer> getNewsFeed(int userId) {
        Set<Integer> users = new HashSet<>(follows.getOrDefault(userId, Set.of()));
        users.add(userId);
        // heap entries: {time, tweetId, userId, indexInUserList}
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        for (int u : users) {
            List<int[]> t = tweets.getOrDefault(u, List.of());
            if (!t.isEmpty()) {
                int[] last = t.get(t.size() - 1);
                pq.offer(new int[]{last[0], last[1], u, t.size() - 1});
            }
        }
        List<Integer> feed = new ArrayList<>();
        while (!pq.isEmpty() && feed.size() < 10) {
            int[] top = pq.poll();
            feed.add(top[1]);
            List<int[]> t = tweets.get(top[2]);
            if (top[3] > 0) {
                int[] prev = t.get(top[3] - 1);
                pq.offer(new int[]{prev[0], prev[1], top[2], top[3] - 1});
            }
        }
        return feed;
    }
}
```

## Complexity
postTweet O(1). getNewsFeed O(F log F) where F = number of followed users, plus up to 10 pops.

## Pitfalls
- Max-heap on time: comparator `Integer.compare(b[0], a[0])`.
- Include the user's own tweets.
- Avoid overflow on timestamps if you use subtraction in the comparator.

## Clarifying questions
- Tweet IDs unique?
- Feed size fixed at 10?
- Follow self allowed?

## Recall
<details><summary>Answer</summary>

Why use a heap over users rather than merging all tweets and sorting? The heap lets you stop after 10 items and touches only one tweet per user per step, so cost depends on the feed size, not all tweets.
</details>
