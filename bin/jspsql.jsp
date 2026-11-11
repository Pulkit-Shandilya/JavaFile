<%@ page import="java.sql.*" %>
<html>
<head>
    <title>Student Database</title>
</head>
<body>
    <h2>Student Registration</h2>

    <form method="post">
        <label>
            Roll Number:
            <input type="number" name="rollno" required>
        </label>
        <br><br>

        <label>
            Student Name:
            <input type="text" name="name" required>
        </label>
        <br><br>

        <input type="submit" value="Save Student">
    </form>

    <%
        if ("POST".equalsIgnoreCase(request.getMethod())) {
            try {
                int rollno = Integer.parseInt(request.getParameter("rollno"));
                String name = request.getParameter("name");

                Class.forName("com.mysql.cj.jdbc.Driver");

                try (
                    Connection con = DriverManager.getConnection(
                        "jdbc:mysql://localhost:3306/javadb",
                        "root",
                        "student"
                    );
                    PreparedStatement ps = con.prepareStatement(
                        "INSERT INTO student(rollno, name) VALUES (?, ?)"
                    )
                ) {
                    ps.setInt(1, rollno);
                    ps.setString(2, name);

                    int result = ps.executeUpdate();
                    if (result > 0) {
                        out.println("<p>Student saved successfully!</p>");
                    }
                }
            } catch (Exception e) {
                application.log("Student database error", e);
                out.println(
                    "<p>Database operation failed. Check the Tomcat logs.</p>"
                );
            }
        }
    %>
</body>
</html>