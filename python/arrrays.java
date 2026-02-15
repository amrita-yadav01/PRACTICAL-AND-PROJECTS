public class arrrays {

    public static void change(int marks[]){
        for(int i=0;i<marks.length;i++){
            marks[i]=marks[i]+2;

        }
    }
    public static int linear(int mark[],int key){
        for(int i=0;i<mark.length;i++){
            if(mark[i]==key){
                return i;
            }
        }
        return -1;

    }
    public static int largest(int mark[]){
        int largests=Integer.MIN_VALUE;
        for(int i=0;i<mark.length;i++){
            if(mark[i]<largests){
                largests=mark[i];
            }
        }
        return largests;
    }


    public static void main(String[]args){
        int marks[]={12,23,34};
        int mark[]={12,23,34,45,56,78,89,90};
        int key=5;


        //change(marks);
        //int value=linear( mark , key);
        //System.out.println(value);
        System.out.println(largest(mark));


        // creating an arrray with the size
        //int marks [] = new int [20];
        // creating array directly not declaring the size
        //int nums[] ={12,23,45,67};
        //for(int i=0;i<marks.length;i++){
            //System.out.print(marks[i]+" ");
        //}
        


        

    }
    
}
