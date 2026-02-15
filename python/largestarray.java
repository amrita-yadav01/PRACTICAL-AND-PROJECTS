public class largestarray {
    // taking the largest value from the array
    public static int large(int numbers[]){
        int largest=Integer.MIN_VALUE;
        for(int i=0;i<numbers.length;i++){
            if(numbers[i]>largest){
                largest=numbers[i];

            }
        }
        return largest ;

    }
    // taking the smallest value in the array
    public static int small(int numbers []){
        int smallest =Integer.MAX_VALUE;
        for(int i=0;i<numbers.length;i++){
            if(numbers[i]<smallest){
                smallest=numbers[i];
            }
        }
        return smallest;
    }








    public static void main(String args[]){
        int numbers []={12,23,34,45,56,67,78,89,90};
        System.out.println(large(numbers));
        System.out.println(small(numbers));


    }
    
}
