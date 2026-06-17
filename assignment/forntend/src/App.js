import {useState,useEffect} from "react";

export default function App() {

  const [url,setUrl]=useState("");
  const [data,setData]=useState([]);

  const load=()=>fetch("http://localhost:8000/urls")
    .then(r=>r.json())
    .then(setData);

  const add=async()=>{
    await fetch("http://localhost:8000/urls",{
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({url})
    });
    setUrl("");
    load();
  };

  useEffect(()=>{
    load();
    const t=setInterval(load,10000);
    return ()=>clearInterval(t);
  },[]);

  return (
    <div>
      <h2>Uptime Monitor</h2>

      <input
        value={url}
        onChange={e=>setUrl(e.target.value)}
        placeholder="https://example.com"
      />

      <button onClick={add}>Add</button>

      <table border="1">
        <thead>
          <tr>
            <th>URL</th>
            <th>Status</th>
            <th>Response(ms)</th>
          </tr>
        </thead>

        <tbody>
          {data.map(x=>(
            <tr key={x.id}>
              <td>{x.url}</td>
              <td>{x.status}</td>
              <td>{x.response_time}</td>
            </tr>
          ))}
        </tbody>

      </table>
    </div>
  );
}