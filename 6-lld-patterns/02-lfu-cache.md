# 6.2 LFU Cache
Status: `new`

## Prompt
Design a cache with `get` and `put` in O(1). When full, evict the least frequently used key; break ties by least recently used.

## Visual
```
keyToVal:  key → value
keyToFreq: key → frequency
freqToKeys: freq → LinkedHashSet of keys (insertion order = recency)
minFreq:   smallest frequency currently present

get(k) or put(k) existing:
  remove k from freqToKeys[f], add to freqToKeys[f+1]
  if list[f] empty and f == minFreq → minFreq++

put(new) when full:
  evict first key in freqToKeys[minFreq]
  insert new with freq 1, minFreq = 1
```

## Java template
```java
class LFUCache {
    private final int cap;
    private int minFreq;
    private final Map<Integer, Integer> val = new HashMap<>();
    private final Map<Integer, Integer> freq = new HashMap<>();
    private final Map<Integer, LinkedHashSet<Integer>> byFreq = new HashMap<>();

    LFUCache(int capacity) { cap = capacity; }

    public int get(int key) {
        if (!val.containsKey(key)) return -1;
        touch(key);
        return val.get(key);
    }

    public void put(int key, int value) {
        if (cap == 0) return;
        if (val.containsKey(key)) {
            val.put(key, value);
            touch(key);
            return;
        }
        if (val.size() == cap) {
            LinkedHashSet<Integer> set = byFreq.get(minFreq);
            int evict = set.iterator().next();
            set.remove(evict);
            val.remove(evict); freq.remove(evict);
        }
        val.put(key, value);
        freq.put(key, 1);
        byFreq.computeIfAbsent(1, x -> new LinkedHashSet<>()).add(key);
        minFreq = 1;
    }

    private void touch(int key) {
        int f = freq.get(key);
        byFreq.get(f).remove(key);
        if (byFreq.get(f).isEmpty()) {
            byFreq.remove(f);
            if (minFreq == f) minFreq++;
        }
        freq.put(key, f + 1);
        byFreq.computeIfAbsent(f + 1, x -> new LinkedHashSet<>()).add(key);
    }
}
```

## Complexity
get and put: O(1) average. Space O(capacity).

## Pitfalls
- Forgetting to update `minFreq` when its bucket empties.
- Using a plain HashSet loses recency tie-breaking; use LinkedHashSet.
- Capacity 0 must return without storing.

## Clarifying questions
- Tie-break rule?
- Does `put` on an existing key count as a use?

## Recall
<details><summary>Answer</summary>

When is `minFreq` reset to 1? On insertion of a new key, since it has frequency 1 and is now the minimum.
</details>
