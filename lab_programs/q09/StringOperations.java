public class StringOperations {
    public static void main(String[] args) {
        String s = "  Java Programming  ";
        System.out.println("Original = '" + s + "'");
        System.out.println("Length = " + s.length());
        String t = s.trim();
        System.out.println("Trim = '" + t + "'");
        System.out.println("Uppercase = " + t.toUpperCase());
        System.out.println("Lowercase = " + t.toLowerCase());
        System.out.println("Substring(0, 4) = " + t.substring(0, 4));
        System.out.println("charAt(5) = " + t.charAt(5));
        System.out.println("Concat = " + t.concat(" Lab"));
        System.out.println("Replace = " + t.replace("Java", "Core Java"));
        System.out.println("indexOf = " + t.indexOf("Programming"));
        System.out.println("compareTo = " + "Java".compareTo("Java"));
        System.out.println("startsWith = " + t.startsWith("Java"));
        System.out.println("endsWith = " + t.endsWith("ing"));
    }
}
