public class prefix_sum_subbarray {

    // Method to compute prefix sum and return it
    public static int[] prefix(int numbers[]) {
        int prefixs[] = new int[numbers.length];
        prefixs[0] = numbers[0];  // fix: correct initialization

        for (int i = 1; i < numbers.length; i++) {
            prefixs[i] = prefixs[i - 1] + numbers[i];
        }

        return prefixs;  // return the array to main
    }

    public static void main(String[] args) {
        int numbers[] = {2, 4, 6, 8, 9};

        // store the returned prefix array
        int prefixs[] = prefix(numbers);

        // print the prefix sum array
        for (int i = 0; i < prefixs.length; i++) {
            System.out.print(prefixs[i] + " ");
        }
        System.out.println();
    }
}