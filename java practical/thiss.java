public class thiss {
    int age;
    String name;

    void setdetail(int age,String name){
        this.name=name;
        this.age=age;
    }
    void displaydeyail(){
        System.out.println("name  : "+name);
        System.out.println("age : "+ age );
    }
    public static void main (String[]args){
        thiss t=new thiss();
        t.setdetail(17,"amruta");
        t.displaydeyail();
    }
    
}
