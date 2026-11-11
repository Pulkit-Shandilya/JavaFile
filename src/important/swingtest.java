package important;
import java.awt.GridLayout;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class swingtest {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(swingtest::createEmployeeForm);
    }

    private static void createEmployeeForm() {
        JFrame frame = new JFrame("Employee Details");
        JTextField idField = new JTextField();
        JTextField nameField = new JTextField();
        JComboBox<String> departmentBox = new JComboBox<>(
            new String[] {"HR", "Finance", "IT", "Sales"}
        );
        JTextField salaryField = new JTextField();
        JButton saveButton = new JButton("Save Employee");

        frame.setLayout(new GridLayout(5, 2, 8, 8));
        frame.add(new JLabel("Employee ID:"));
        frame.add(idField);
        frame.add(new JLabel("Employee Name:"));
        frame.add(nameField);
        frame.add(new JLabel("Department:"));
        frame.add(departmentBox);
        frame.add(new JLabel("Salary:"));
        frame.add(salaryField);
        frame.add(new JLabel());
        frame.add(saveButton);

        saveButton.addActionListener(event -> {
            String details = "Employee ID: " + idField.getText()
                + "\nName: " + nameField.getText()
                + "\nDepartment: " + departmentBox.getSelectedItem()
                + "\nSalary: " + salaryField.getText();
            javax.swing.JOptionPane.showMessageDialog(frame, details);
        });

        frame.setSize(400, 250);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }
}
