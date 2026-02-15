public class test_patterns {
    public static void halfdia(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("*");
                
            }
            System.out.println();
        }
        //System.out.println();
        for(int i=3;i>1;i--){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("*");
                
            }
            System.out.println();


            /*for(int j=1;j<=i;i++){
                System.out.print(" ");
            }
            for(int j=1;j<=n-i;j++){
                System.out.print("*");
            }
            System.out.println();
        }/* */

    }
    public static void main (String[]args){
        

    }


    
}
    