export function lengthOfLongestSubstring(s: string): number {
    const lastSeen = new Map<string, number>();
    let left = 0;
    let max = 0;

    for (let right = 0; right < s.length; right++) {
        const ch = s[right];
        if (lastSeen.has(ch) && lastSeen.get(ch)! >= left) {
            left = lastSeen.get(ch)! + 1;
        }
        lastSeen.set(ch, right);
        max = Math.max(max, right - left + 1);
    }

    return max;
}
