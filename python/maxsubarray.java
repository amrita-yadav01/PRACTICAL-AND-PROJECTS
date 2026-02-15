public class maxsubarray {
    //(TYPE 1 OF CALCULATING MAXIMUM SUM OF SUBBARRAY) BRUTE FORCE---
    public static void sumofsubarrayUSING_BRUTE_FORCE(int num []){
        int maxsum=Integer.MIN_VALUE;
        int currsum=0;
        for(int i=0;i<num.length;i++){
            for(int j=i;j<num.length;j++){
                currsum=0;
                for(int k=i;k<=j;k++){
                    currsum+=num[k];
                    

                }
                System.out.println(currsum);
                if(currsum>maxsum){
                    maxsum=currsum;

                }
            }

        }
        System.out.println("maxsum is"+maxsum);
    }
    ///(TYPE 2 CLACULATING SUM OF SUBBARRAY USING(KADANE'S ALGORITHMN : ) )
    public class KadaneAlgorithm {
    // Kadane's Algorithm Function
    public static int kadane(int nums[]) {
        int currentSum = 0;
        int max_v = Integer.MIN_VALUE;

        for (int i = 0; i < nums.length; i++) {
            currentSum += nums[i];  // Add current element

            // Update max sum if current sum is greater
            if (currentSum > max_v) {
                max_v = currentSum;
            }

            // If current sum becomes negative, reset it to 0
            if (currentSum < 0) {
                currentSum = 0;
            }
        }

        return max_v;  // return the maximum subarray sum
    }

    public static void main(String[] args) {
        int nums[] = {-1, -2, -4, 4, 5};

        int result = kadane(nums);  // store the returned value
        System.out.println("Maximum Subarray Sum = " + result);
    }

    