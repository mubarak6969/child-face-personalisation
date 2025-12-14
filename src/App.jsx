import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [resultImage, setResultImage] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setResultImage(null);
  };

  const handleGenerate = async () => {
    if (!file) {
      alert("Please select an image first");
      return;
    }

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        body: formData,
      });

      const blob = await response.blob();
      const imageUrl = URL.createObjectURL(blob);
      setResultImage(imageUrl);
    } catch (err) {
      alert("Something went wrong");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h2>Child Face Personalisation</h2>

      <input type="file" accept="image/*" onChange={handleFileChange} />
      <br /><br />

      <button onClick={handleGenerate} disabled={loading}>
        {loading ? "Generating..." : "Generate"}
      </button>

      <br /><br />

      {resultImage && (
        <div>
          <h3>Personalised Result</h3>
          <img
            src={resultImage}
            alt="Result"
            style={{ maxWidth: "400px", border: "1px solid #ccc" }}
          />
        </div>
      )}
    </div>
  );
}

export default App;
