
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:5000";

export async function generateStudyMaterial(topic) {
  let response;

  // Send request to Flask backend
  try {
    response = await fetch(`${API_BASE_URL}/api/study-material`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ topic }),
    });
  } catch {
    throw new Error(
      "Cannot connect to the server. Check whether the Flask backend is running."
    );
  }

  // Parse response
  let result;

  try {
    result = await response.json();
  } catch {
    throw new Error("The server returned an invalid response.");
  }

  // Handle HTTP errors
  if (!response.ok) {
    throw new Error(
      result.error || result.message || "Failed to generate study material."
    );
  }

  // Validate backend response
  if (!result.success || !result.data) {
    throw new Error("Invalid response received from the server.");
  }

  return result.data;
}
