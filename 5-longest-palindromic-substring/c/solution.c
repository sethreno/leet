char *longestPalindrome(char *s) {
    int slen = strlen(s);
    if (slen == 0) return s;

    /* Transform: "abc" -> "^#a#b#c#$" */
    int tlen = 2 * slen + 3;
    char *t = malloc(tlen + 1);
    t[0] = '^';
    t[1] = '#';
    for (int k = 0; k < slen; k++) {
        t[2 + k * 2] = s[k];
        t[3 + k * 2] = '#';
    }
    t[tlen - 1] = '$';
    t[tlen] = '\0';

    int *radii = calloc(tlen, sizeof(int));
    int center = 0, right = 0, best_center = 0;

    /* skip sentinel chars at index 0 and tlen-1 */
    for (int i = 1; i < tlen - 1; i++) {
        if (i > center && i < right) {
            int mirror = 2 * center - i;
            int rem = right - i;
            radii[i] = radii[mirror] < rem ? radii[mirror] : rem;
        }

        int lo = i - radii[i] - 1;
        int hi = i + radii[i] + 1;
        while (t[lo] == t[hi]) {
            radii[i]++;
            lo--;
            hi++;
        }

        if (radii[i] > right - center) {
            center = i;
            right = i + radii[i];

            if (radii[i] > radii[best_center])
                best_center = i;
        }

        if (radii[best_center] >= tlen - 1 - i)
            break;
    }

    int start = (best_center - radii[best_center]) / 2;
    int length = radii[best_center];

    char *result = malloc(length + 1);
    memcpy(result, s + start, length);
    result[length] = '\0';

    free(t);
    free(radii);
    return result;
}
