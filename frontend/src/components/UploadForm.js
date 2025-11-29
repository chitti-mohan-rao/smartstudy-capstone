import React, {useState} from "react";
const API = process.env.REACT_APP_API_BASE || "http://localhost:8000";

export default function UploadForm(){
  const [file, setFile] = useState(null);
  const [fileId, setFileId] = useState("");
  const [summary, setSummary] = useState("");
  const [quiz, setQuiz] = useState([]);
  const [query, setQuery] = useState("");
  const [answer, setAnswer] = useState("");

  async function upload(){
    if(!file) return alert("Choose a PDF");
    const fd = new FormData();
    fd.append("file", file);
    const r = await fetch(`${API}/upload`, {method:"POST", body: fd});
    const j = await r.json();
    if(r.ok) {
      setFileId(j.file_id);
      alert("Uploaded: "+j.file_id);
    } else alert(JSON.stringify(j));
  }

  async function genNotes(){
    if(!fileId) return alert("Upload first");
    const r = await fetch(`${API}/generate/notes`, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({file_id:fileId})});
    const j = await r.json();
    setSummary(j.summary || "");
  }

  async function genQuiz(){
    if(!fileId) return alert("Upload first");
    const r = await fetch(`${API}/generate/quiz`, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({file_id:fileId, num_questions:5})});
    const j = await r.json();
    setQuiz(j.quiz || []);
  }

  async function ask(){
    if(!fileId || !query) return alert("Upload and type a query");
    const r = await fetch(`${API}/qa`, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({file_id:fileId, query})});
    const j = await r.json();
    setAnswer(j.answer || "");
  }

  return (
    <div className="card">
      <div>
        <input type="file" accept="application/pdf" onChange={e=>setFile(e.target.files[0])}/>
        <button onClick={upload}>Upload</button>
      </div>

      <div style={{marginTop:10}}>
        <button onClick={genNotes}>Generate Notes</button>
        <button onClick={genQuiz} style={{marginLeft:8}}>Generate Quiz</button>
      </div>

      <div className="output"><h3>Summary</h3><pre>{summary}</pre></div>

      <div className="output"><h3>Quiz</h3>{quiz.map((q,i)=>(
        <div key={i}><b>{i+1}. {q.question}</b><ul>{q.options?.map((o,j)=><li key={j}>{o}</li>)}</ul></div>
      ))}</div>

      <div style={{marginTop:10}}>
        <input value={query} onChange={e=>setQuery(e.target.value)} placeholder="Ask a question" style={{width:"60%"}}/>
        <button onClick={ask} style={{marginLeft:8}}>Ask</button>
      </div>

      <div className="output"><h3>Answer</h3><pre>{answer}</pre></div>
    </div>
  );
}
