package important;

import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;

public class retrievefile {
	public static void retrieve(String serverUrl, String localPath) throws IOException {
		try (InputStream input = URI.create(serverUrl).toURL().openStream()) {
			Files.copy(input, Path.of(localPath), StandardCopyOption.REPLACE_EXISTING);
		}
	}
}
