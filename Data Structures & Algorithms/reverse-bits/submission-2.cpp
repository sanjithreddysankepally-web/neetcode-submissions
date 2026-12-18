class Solution {
public:
    uint32_t reverseBits(uint32_t n) {
        int i =0;
        int answer = 0;
        while (i < 32) { 
            int digit = n & 1;

            n = n>>1;
            answer = (answer << 1) | digit;
            i++;

        }
        return answer;
    }
};
