public class SORTED{

    public static void sorting(int []arrs){
        for(int i=0;i<arrs.length-1;i++){
            for(int j=0;j<arrs.length-1-i;j++){
                if(arrs[j]<arrs[j+1]){
                    int temp= arrs[j];
                    arrs[j]=arrs[j+1];
                    arrs[j+1]=temp;
                }
            }

        }
    }
    public static void main(String []args){

        int []arrs={4,5,1,2,3};
        sorting(arrs);
        for(int i=0;i<arrs.length;i++){
            System.out.print(arrs[i]+" ");
        }
    }
}