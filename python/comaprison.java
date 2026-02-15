public class comaprison {
    public static void main(String[]args){
        String s1="tony";
        String s2="tony";
        String s3=new String("tony");
        if (s1==s2){
            System.out.println("equal");
        }
        else{
            System.out.println("npt equal");
        }
           if (s1.equals(s3)){
            System.out.println("equal");
        }
        else{
            System.out.println("npt equal");
        }



    // substrings
    String name="helloworls";
    int si=0;
    int ei=5;
    String substr="";
    for(int i=si;i<ei;i++){
        substr+=name.charAt(i);


    }
    System.out.println(substr);

    }
    
}
