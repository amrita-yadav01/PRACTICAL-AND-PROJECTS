public class advancedprints {
    public static void hollow(int row,int col){
        for(int i=1;i<=row;i++){
            for(int j=1;j<=col;j++){
                if(i==1||i==row||j==1||j==col){
                    System.out.print("*");
                }else{
                    System.out.print(" ");
                }
            }
            System.out.println();
        }
        
    }

    //inverted half pyramid
    public static void half(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
            System.out.println();

        }
    }
    public static void py(int m){
        for(int i=1;i<=m;i++){
            for(int star=1;star<=m-i+1;star++){
                System.out.print(star);
            }
            System.out.println();
        }
    }
    //floyd triangle
    public static void tri(int y){
        int ch =1;
        for(int i=1;i<=y;i++){
            for(int j=1;j<=i;j++){
                System.out.print(ch);
                ch ++;

            }
            System.err.println();
        }
    }
    //0-1 star print
    public static void zero_one_print(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                if((i+j) % 2==0){
                    System.out.print("1");   
                }else{
                    System.out.print("0");
                }
            }System.out.println();
        }//System.out.println();
    }
    //butterfly pattern
    public static void butterfly(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
            for(int j=1;j<=2*(n-i);j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
        System.out.println()     ;                       
        }
        for(int i=n;i>=1;i--){
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
            for(int j=1;j<=2*(n-i);j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
        System.out.println()     ; 

        }
        //rhombus

    }
    public static void rhombus(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" "); 
            }
            for(int j=1;j<=n;j++){
                System.out.print("*");
            }
            
        System.out.println(); 
        }
    }
    public static void diamond(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i*2-1;j++){
                System.out.print("*");
            }
            System.out.println();
        }
        for(int i=n;i>=1;i--){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i*2-1;j++){
                System.out.print("*");
            }
            System.out.println();

        }

    }
    //number pyramid
    public static void number(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");

            }
            for(int j=1;j<=i;j++){
                System.out.print(i+" ");
            }
            System.out.println();
        }
    }
    //palindromicpatternwithnumbers
    public static void plaindrome(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            
            }
            for(int j=i;j>=1;j--){
                System.out.print(j);
            }
            for(int j=2;j<=i;j++){
                System.err.print(j);

            }
            System.err.println();
        }
    }




    




    public static void main(String[]args){
        //hollow(4,5);
        half(7);
        py(6);
        //tri(5);
        //zero_one_print(4);
        butterfly(4);
        //rhombus(5);
        diamond(4);
        //number(5);
        //plaindrome(5);
    }
}



