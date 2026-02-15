public class reversearray {
    public static void reverse(int numbers []){
        int first =0,last=numbers.length-1;
        while(first<last){
            int temp=numbers[last];
            numbers[last]=numbers[first];
            numbers[first]=temp;
            first ++;
            last --;
        }
        
    }
    public static void main(String []args){
        int numbers []={12,23,34,45,56,67,78,89,90};
        reverse(numbers);
        for(int i=0;i<numbers.length;i++){
            System.out.print(numbers[i]+" ");
        }
    }
}
