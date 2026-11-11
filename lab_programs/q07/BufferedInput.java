import java.io.BufferedReader;
import java.io.InputStreamReader;

public class BufferedInput {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(
                new InputStreamReader(System.in));
        System.out.println("Enter your city:");
        String city = br.readLine();
        System.out.println("Enter your marks:");
        int marks = Integer.parseInt(br.readLine());
        System.out.println("City = " + city);
        System.out.println("Marks = " + marks);
        br.close();
    }
}
