import java.util.*;
public class bitwisemanipulation {

    public static int getith(int n,int i){
        int bitwises=1<<i;
        if((n & bitwises)==0){
            return 0;
        }else{
            return 1;
        }


    }
    public static int setith(int n,int i){
        int setsith=i<<3;
        return n | setsith;

    }
    public static int clearith(int n,int i){
        int cleariths=~(1<<i);
        return n & cleariths;

    }
    public static int lastclaer(int n,int i){
        int clear =~(0)<<i;
        return n & clear;
    }
    public static int clearithinrange(int n,int i,int j){
        int clears=((~0)<<(j+1));
        int getsss=(1<<i)-1;
        int getsor=clears|getsss;
        return n & getsor;
    }
    public static boolean twotothepower(int n){
        return (n &(n-1))==0;
    }
    public static int countbit(int n){
        int count =0;
        while(n>0){
            if((n & 1)!=0){
                count ++;
            }
             n=n>>1;
        }
        return count ;
    }
    public static int expofast(int a,int n){
        int ans=1;
        while(n>0){
        if((n & 1)!=0){
            ans=ans * a;
        }
        a=a*a;
        n=n>>1;
        }
        return ans;
    }
    public static void main(String[]args){
        //and operator
        System.out.println((5 &6));
        // OR opetor
        System.out.println((5 |6));
        // xor operator;
        System.out.println((5 ^6));
        // check if nu
        // mber is odd or even
        Scanner sc = new Scanner(System.in);
        int n=sc.nextInt();
        int bitwise=1;
        if((n & bitwise)==0){
            System.out.println("the number is even");
        }
        else{
            System.out.println("the number is odd");
        }
        //System.out.println(getith(10,2));
        //System.out.println(setith(10,2));
        //System.out.println(clearith(10,1));
        //System.out.println(lastclaer(15,2));
        //System.out.println(clearithinrange(10, 2, 4));
        //System.out.println(twotothepower(8));
        //System.out.println(countbit(8));
        System.out.println(expofast(3,5));

        

    }
    
}
