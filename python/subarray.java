public class subarray {
    public static void subarray(int num []){
        for(int i=0;i<num.length;i++){
            for(int j=i;j<num.length;j++){
                for(int k=i;k<=j;k++){
                    System.out.print(k+" ");

                }
                System.out.println();
            }

        }
    }
    public static void main(String[]args){
        int num  []={2,4,6,8};
        subarray(num);

    }
    
}
