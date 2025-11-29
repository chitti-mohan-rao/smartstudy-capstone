import React from "react";
import UploadForm from "./components/UploadForm";

function App(){
  return (
    <div className="container">
      <h1>SmartStudy — Prototype</h1>
      <p>Upload PDF → Generate notes, quizzes, and ask questions.</p>
      <UploadForm />
    </div>
  );
}

export default App;
