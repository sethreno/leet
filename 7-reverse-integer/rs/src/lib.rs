pub struct Solution;

impl Solution {
    pub fn reverse(x: i32) -> i32 {
        let sign: i32 = if x < 0 { -1 } else { 1 };
        let mut x = x.unsigned_abs();
        let mut result: i32 = 0;

        while x != 0 {
            let digit = (x % 10) as i32;
            x /= 10;
            result = match result.checked_mul(10).and_then(|r| r.checked_add(digit)) {
                Some(v) => v,
                None => return 0,
            };
        }

        result * sign
    }
}

#[cfg(test)]
mod tests {
    use super::Solution;

    #[test]
    fn test_positive() {
        assert_eq!(Solution::reverse(123), 321);
    }

    #[test]
    fn test_negative() {
        assert_eq!(Solution::reverse(-123), -321);
    }

    #[test]
    fn test_trailing_zero() {
        assert_eq!(Solution::reverse(120), 21);
    }

    #[test]
    fn test_zero() {
        assert_eq!(Solution::reverse(0), 0);
    }

    #[test]
    fn test_overflow_positive() {
        assert_eq!(Solution::reverse(1534236469), 0);
    }

    #[test]
    fn test_single_digit() {
        assert_eq!(Solution::reverse(9), 9);
    }
}
