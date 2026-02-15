public class sumofdiagonal{
    public static void main(String[]args){
        int diagonal [][]={
            {1,2,3,4},
            {5,6,7,8},
            {9,10,11,12},
            {13,14,15,16}
        };
        int sum=0;

        for(int i=0;i<diagonal.length;i++){
            for(int j=0;j<diagonal[0].length;j++){
                if(i==j){
                    sum+=diagonal[i][j];
                }
                if(i+j==diagonal.length-1){
                    sum+=diagonal[i][j];


                }
            }
            
        }
        System.out.println(sum);


    }
}