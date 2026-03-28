pub fn longest_palindrome(s: String) -> String {
    let s = s.as_bytes();
    let slen = s.len();

    // Transform: "abc" -> "^#a#b#c#$"
    let tlen = 2 * slen + 3;
    let mut t = Vec::with_capacity(tlen);
    t.push(b'^');
    t.push(b'#');
    for &c in s {
        t.push(c);
        t.push(b'#');
    }
    t.push(b'$');

    let mut radii = vec![0usize; tlen];
    let mut center = 0usize;
    let mut right = 0usize;
    let mut best_center = 0usize;

    // skip sentinel chars at index 0 and tlen-1
    for i in 1..tlen - 1 {
        if i > center && i < right {
            let mirror = 2 * center - i;
            radii[i] = radii[mirror].min(right - i);
        }

        let mut lo = i - radii[i] - 1;
        let mut hi = i + radii[i] + 1;
        while t[lo] == t[hi] {
            radii[i] += 1;
            lo -= 1;
            hi += 1;
        }

        if radii[i] > right - center {
            center = i;
            right = i + radii[i];

            if radii[i] > radii[best_center] {
                best_center = i;
            }
        }

        if radii[best_center] >= tlen - 1 - i {
            break;
        }
    }

    let start = (best_center - radii[best_center]) / 2;
    let length = radii[best_center];
    String::from_utf8(s[start..start + length].to_vec()).unwrap()
}
