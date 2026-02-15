public class java  {
    // right angle print
    public static void right(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print("*");
            }
            System.out.println();

        }
    }
    // inverted star
    public static void invert(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print("*");
            }
            System.out.println();
        }
    }
    // half pyramid with numbers
    public static void nums(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print(j);
            }
            System.out.println();
        }
    }
    // incersaing alphabet print
    public static void alphabet(int n){
        char ch='A';
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print(ch);
                ch ++ ;

            }
            System.out.println();
        }
    }
    // rotated half pyramid
    public static void half(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(" ");
            }
            for(int j=1;j<=i;j++){
                System.out.print("x");
            }
            System.err.println();
        }
    }
    // inverted peint with numbs
    public static void prints(int n){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n-i;j++){
                System.out.print(j);
            }
            System.out.println();
        }
    }
    // flyods triangle
    public static void flyods(int n){
        int k=1;
        for(int i=1;i<=n;i++){
            for(int j=1;j<=i;j++){
                System.out.print(k);
                k ++ ;
            }
            System.out.println();
        }
    }

    public static void main (String[]args){
        right(5);
        invert(5);
        nums(5);
        alphabet(5);
        half(5);
        prints(5);
        flyods(4);

    }

    
}
