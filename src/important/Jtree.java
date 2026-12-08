package important;

import javax.swing.JFrame;
import javax.swing.JScrollPane;
import javax.swing.JTree;
import javax.swing.SwingUtilities;
import javax.swing.tree.DefaultMutableTreeNode;

public class Jtree {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Jtree::createTreeWindow);
    }

    private static void createTreeWindow() {
        DefaultMutableTreeNode root = new DefaultMutableTreeNode("Company");

        DefaultMutableTreeNode employees = new DefaultMutableTreeNode("Employees");
        employees.add(new DefaultMutableTreeNode("Pulkit"));
        employees.add(new DefaultMutableTreeNode("Aman"));

        DefaultMutableTreeNode departments = new DefaultMutableTreeNode("Departments");
        departments.add(new DefaultMutableTreeNode("Human Resources"));
        departments.add(new DefaultMutableTreeNode("Finance"));
        departments.add(new DefaultMutableTreeNode("Information Technology"));

        root.add(employees);
        root.add(departments);

        JTree tree = new JTree(root);
        JFrame frame = new JFrame("Company JTree");

        frame.add(new JScrollPane(tree));
        frame.setSize(400, 300);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }
}
