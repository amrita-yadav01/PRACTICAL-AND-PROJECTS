public class stringss {
    public static boolean ispalindrome(String str){
        for(int i=0;i<str.length()/2;i++){
            int n=str.length();
            if(str.charAt(i)!=str.charAt(n-1-i)){
            
                return false;

            }

        }
        return true;

    }
    public static void main(String args[]){
        String name="amrita";
        System.out.println(name.charAt(3));

        for(int i=0;i<name.length();i++){
            //System.out.println(name.charAt(3));
            System.out.println(name.charAt(i));
            String str="noon";
            System.out.println(ispalindrome(str));


        }


    }
    
}
