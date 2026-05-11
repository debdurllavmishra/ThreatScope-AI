import React, { useState } from "react";

function Upload() {
  const [file, setFile] = useState(null);

  const uploadFile = async () => {
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://localhost:8000/analyze/", {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    localStorage.setItem("result", JSON.stringify(data));
    window.location.reload();
  };

  return (
    <div>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={uploadFile}>Analyze</button>
    </div>
  );
}

export default Upload;
