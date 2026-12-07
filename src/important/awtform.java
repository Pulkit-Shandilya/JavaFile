package important;

import java.awt.Button;
import java.awt.Frame;
import java.awt.GridLayout;
import java.awt.Label;
import java.awt.TextField;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

public class awtform {
    public static void main(String[] args) {
        Frame frame = new Frame("Employee Details");
        TextField idField = new TextField();
        TextField nameField = new TextField();
        TextField departmentField = new TextField();
        TextField salaryField = new TextField();
        Button submitButton = new Button("Submit");

        frame.setLayout(new GridLayout(5, 2, 8, 8));
        frame.add(new Label("Employee ID:"));
        frame.add(idField);
        frame.add(new Label("Employee Name:"));
        frame.add(nameField);
        frame.add(new Label("Department:"));
        frame.add(departmentField);
        frame.add(new Label("Salary:"));
        frame.add(salaryField);
        frame.add(new Label());
        frame.add(submitButton);

        submitButton.addActionListener(event -> {
            String details = "Employee ID: " + idField.getText()
                    + "\nName: " + nameField.getText()
                    + "\nDepartment: " + departmentField.getText()
                    + "\nSalary: " + salaryField.getText();
            System.out.println(details);
        });

        frame.addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent event) {
                frame.dispose();
            }
        });

        frame.setSize(400, 250);
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }
}
