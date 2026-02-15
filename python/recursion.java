public class recursion {
    public static void printdec(int n){
        if(n==1){
            System.out.println(1);
            return;
        }
        System.out.println(n +" ");
        printdec(n-1);
    }
    public static void printinc(int n){
        if(n==1){
            System.out.println(1);
            return;

        }
        printinc(n-1);
        System.out.println(n +" ");

    }
    public static int factorial(int n){
        if(n==0){
            return 1;
        }
        int fnm=factorial(n-1);
        int value=n *fnm;
        return value;
    }
    public static int sumofn(int n){
        if(n==1){
            return 1;
        }
        int fnm=sumofn(n-1);
        int value1=n +fnm;
        return value1;
    }
    public static int fib(int n){
        if(n==1 |n==0){
            return n;
        }
        int first =fib(n-1);
        int second =fib(n-2);
        int val=first+second;
        return val;
    }

    public static boolean issorted(int arrs[],int i){
        if(i==arrs.length-1){
            return true;
        }
        if(arrs[i]>arrs[i+1]){
            return false;
        }
        return issorted(arrs,i+1);

    }
    public static int first(int []arrs,int key,int i){
        if(i==arrs.length-1){
            return -1;
        }
        if(key==arrs[i]){
            return i;

        }
        return first(arrs,key,i+1);
    }
    public static int last(int arrs[],int key,int i){
        if(i==arrs.length){
            return -1;
        }
        int islast=last(arrs, key,i+1);
        if(islast==-1&&arrs[i]==key){
            return i;
        }
        return islast;
        
    }
    public static void main(String[]args){
        int n=5;
        int arrs[]={1,2,3,4,4,2,6};
        int key=5;
        //printdec(n);
        //printinc(n);
        //factorial(n);
        //System.out.println(factorial(n));
        //System.out.println(sumofn(n));
       // System.out.println(fib(n));
        //System.out.println(issorted(arrs,0));
        //int arrs[]={1,2,3,4,5};
        //System.out.println(first(arrs,key,0));
        System.out.println(last(arrs,key,0));


    }
    
}
