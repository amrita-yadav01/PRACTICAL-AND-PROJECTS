public class reversenumber {
    public static void main(String[] args) {
        int n=12345;
        while(n>0){
            int lastdigits=n%10;
            System.out.print(lastdigits + " ");
            n= n/10;
           

        }
        System.err.println();

        int ns = 34567;
        int rev=0;
        while(ns>0){
            int lastdigit = ns%10;
            rev= (rev*10) + lastdigit ;
            ns=ns/10;
            
        }
        System.out.println(rev);
    }
    
}
