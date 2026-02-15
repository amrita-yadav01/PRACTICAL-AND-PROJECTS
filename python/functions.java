//import java.util.Scanner;

public class functions {
    public static int hello(){
            System.out.println("hello world");
            return 3;
    }

    //sum
    public static void sums(int a,int b){
        int sum = a+b;
        System.out.println(sum);
        
    }
    //product
    public static int multiply(int sum1,int sum2){
        int product=sum1*sum2;
        return product;
    }
    //factorial
    public static int factorial(int num){
        int f =1;

        for(int i=1;i<=num;i++){
            f=f*i;
        }
        return f;

    }
    //binomial coefficient
    public static int bincoeff(int n,int r){
        int fact_n=factorial(n);
        int fact_r=factorial(r);
        int fact_n_r=factorial(n-r);

        int value=fact_n/(fact_r*fact_n_r);
        return value;
    }
    //prime or not
    public static boolean isprime(int n){
        boolean isprime=true;
        for(int i=2;i<=n-1;i++){
            if(n%i==0){
                isprime=false;
                break;
            }
        }
        return isprime;

    }
    //print prime number in range

    public static void isprimerange(int n){
        for(int i=2;i<=n;i++){
            if(isprime(i)){
                System.out.print(i);
            }
        }
        System.out.println();
    }


    public static void main(String[]args){

        isprimerange(30);
        //System.out.println(isprime(10));
        //System.out.println("binomial coffiecient of the following number : "+bincoeff(5,2));

        //int fact=factorial(5);
        //System.out.println(fact);
        //hello();
        //int prob=multiply(4,4);
        //System.err.println(prob);
        //Scanner sc=new Scanner(System.in);
        //int a = sc.nextInt();
        //int b= sc.nextInt();
        //sums(5,10);
    }
                
}
