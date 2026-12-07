package important;
import java.lang.Exception;

public class variblePlus extends Exception{
    public variblePlus(String message) {
        super(message);
    }
}


public class userdefinedexception {
    void CheckVariable(int x) throws variblePlus {
        if (x < 0) {
            throw new variblePlus("Variable cannot be negative");
        }
    }

    public static void main(String[] args) {
        userdefinedexception obj = new userdefinedexception();
        try {
            obj.CheckVariable(-5);
        } catch (variblePlus e) {
            System.out.println(e.getMessage());
        }
    }
}


