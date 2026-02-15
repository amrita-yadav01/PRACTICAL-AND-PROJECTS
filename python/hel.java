public class hel {
    public static int search(int arr[],int key){
        for(int i=0;i<arr.length;i++){

            if(arr[i]==key){
                return i;
            }
        }
        return -1;
    }
    public static int large(int arr[]){
        int largest=Integer.MIN_VALUE;
        int smallest=Integer.MAX_VALUE;
        for(int i=0;i<arr.length;i++){
            if(arr[i]>largest){
                largest=arr[i];

            }

        }
        for(int i=0;i<arr.length;i++){
            if(arr[i]<smallest){
                smallest=arr[i];
            }
            return smallest;
        }
        return largest;
        //return smallest;
    }
    public static void reverse(int arr[]){
        int first=0;
        int last=arr.length-1;
        while (first<last){
            int temp=arr[last];
            arr[last]=arr[first];
            arr[first]=temp;
            first++;
            last--;
        }
    }
    public static void kadane(int arr[]){
        int cs=0;
        int ms=Integer.MIN_VALUE;
        for(int i=0;i<arr.length;i++){
            cs+=arr[i];
            if (cs<0){
                cs=0;
            }
            ms=Math.max(cs,ms);
        }
        System.out.println(ms);
    }
    public static void maxsub(int arr []){
        int maxsum=Integer.MIN_VALUE;
        //int cs=0;
        for(int i=0;i<arr.length;i++){
            //int start=i;
            for(int j=i;j<arr.length;j++){
                int cs=0;
                //int last=j;
                for(int k=i;k<=j;k++){
                    cs+=arr[k];
                    
                }
                System.out.println(cs);
                if(maxsum<cs){
                    maxsum=cs;
                }
                //if(maxsum<cs){
                    //maxsum=cs;
            }
        }
        System.out.println(maxsum);

    }

    public static void main (String args[]){
        int arr[]={2,4,5,6,7};
        int key=0;
        //int index=search(arr,key);
        /*if(index==-1){
            System.out.println("key not found");

        }
        else{
            System.out.println("key  found"+ index);

        }*/
        //int var=large(arr);
        //System.out.println(var);
        //reverse(arr);
        //for(int i=0;i<arr.length;i++){
            //System.out.println(arr[i]+" ");

        //}//
        /// 
        //kadane(arr);
        maxsub(arr);
        



    }
}