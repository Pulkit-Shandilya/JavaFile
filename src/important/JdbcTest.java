package important;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

public class JdbcTest {
    private static final String URL = "jdbc:mysql://localhost:3306/javadb";
    private static final String USER = "root";
    private static final String PASSWORD = "mypassword123";

    public static void main(String[] args) {
        String createTable = """
            CREATE TABLE IF NOT EXISTS employee (
                id INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                department VARCHAR(100) NOT NULL
            )
            """;
        String insertEmployee =
            "INSERT INTO employee (id, name, department) VALUES (?, ?, ?)"
                + " ON DUPLICATE KEY UPDATE name = ?, department = ?";
        String selectEmployees =
            "SELECT id, name, department FROM employee ORDER BY id";

        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException exception) {
            System.err.println(
                "MySQL Connector/J is missing. Add its JAR to the runtime classpath."
            );
            return;
        }

        try (Connection connection = DriverManager.getConnection(URL, USER, PASSWORD);
                Statement statement = connection.createStatement()) {
            statement.executeUpdate(createTable);

            try (PreparedStatement insert = connection.prepareStatement(insertEmployee)) {
                insert.setInt(1, 101);
                insert.setString(2, "Pulkit");
                insert.setString(3, "IT");
                insert.setString(4, "Pulkit");
                insert.setString(5, "IT");
                insert.executeUpdate();
            }

            try (ResultSet resultSet = statement.executeQuery(selectEmployees)) {
                while (resultSet.next()) {
                    System.out.printf(
                        "ID: %d, Name: %s, Department: %s%n",
                        resultSet.getInt("id"),
                        resultSet.getString("name"),
                        resultSet.getString("department")
                    );
                }
            }
        } catch (SQLException exception) {
            System.err.println("Database connection failed: " + exception.getMessage());
            exception.printStackTrace();
        }
    }
}
