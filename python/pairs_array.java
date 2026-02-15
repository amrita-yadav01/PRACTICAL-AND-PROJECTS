public class pairs_array {
    public static void pairs(int numbers [] ){
        int tp=0;
        for(int i=0;i<numbers.length;i++){
            int curr=numbers[i];
            for(int j=i+1;j<numbers.length;j++){
                tp++;

                System.out.print("("+curr+","+numbers[j]+")");
            }
            System.out.println();
        }
        System.out.println("your total numbers of pairs is"+tp);
    }

    public static void main(String args[]){
        int numbers[]={12,23,34,45,56,67,78};
        pairs(numbers);

    }
    
}
