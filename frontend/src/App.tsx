import { useEffect, useState } from "react";
import type { Gorev, Filtre } from "./types";
import { GorevItem } from "./components/GorevItem";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [gorevler, setGorevler] = useState<Gorev[]>([]);
  const [yeniGorev, setYeniGorev] = useState("");
  const [oneri, setOneri] = useState("");
  const [yukleniyor, setYukleniyor] = useState(false);
  const [filtre, setFiltre] = useState<Filtre>("tumu");
  const [hedef, setHedef] = useState("");
  const [parcaliyor, setParcaliyor] = useState(false);
  const [kullanici, setKullanici] = useState(() => localStorage.getItem("kullanici") || "");
  const [nickInput, setNickInput] = useState("");

  async function gorevleriGetir(aktifKullanici = kullanici) {
    if (!aktifKullanici) return;
    const res = await fetch(`${API_URL}/gorevler?kullanici=${encodeURIComponent(aktifKullanici)}`);
    const data: Gorev[] = await res.json();
    setGorevler(data);
  }

  useEffect(() => {
    if (kullanici) {
      gorevleriGetir(kullanici);
    }
  }, [kullanici]);

  async function gorevEkle() {
    if (!yeniGorev.trim()) return;
    await fetch(`${API_URL}/gorevler`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ad: yeniGorev.trim(), kullanici }),
    });
    setYeniGorev("");
    gorevleriGetir();
  }

  async function gorevTamamla(id: number) {
    await fetch(`${API_URL}/gorevler/${id}`, {
      method: "PUT",
    });
    gorevleriGetir();
  }

  async function gorevSil(id: number) {
    await fetch(`${API_URL}/gorevler/${id}`, {
      method: "DELETE",
    });
    gorevleriGetir();
  }

  async function gorevDuzenle(id: number, eskiAd: string) {
    const yeniAd = prompt("Yeni görev adı:", eskiAd);
    if (!yeniAd || !yeniAd.trim()) return;
    await fetch(`${API_URL}/gorevler/${id}/duzenle`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ad: yeniAd.trim() }),
    });
    gorevleriGetir();
  }

  async function oneriAl() {
    setYukleniyor(true);
    setOneri("Yapay zeka düşünüyor...");
    try {
      const res = await fetch(`${API_URL}/oneri?kullanici=${encodeURIComponent(kullanici)}`);
      const data = await res.json();
      setOneri(data.oneri || data.hata || "Bir hata oluştu.");
    } catch {
      setOneri("Backend'e bağlanılamadı. FastAPI çalışıyor mu?");
    } finally {
      setYukleniyor(false);
    }
  }
  
    async function hedefParcala() {
    if (!hedef.trim()) return;
    setParcaliyor(true);
    try {
      const res = await fetch(`${API_URL}/hedef-parcala`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ hedef: hedef.trim(), kullanici }),
      });
      if (res.ok) {
        setHedef("");
        gorevleriGetir();
      }
    } finally {
      setParcaliyor(false);
    }
  }

  const filtrelenmis = gorevler.filter((g) => {
    if (filtre === "aktif") return !g.bitti;
    if (filtre === "bitti") return g.bitti;
    return true;
  });

  const bitenSayisi = gorevler.filter((g) => g.bitti).length;
  const kalanSayisi = gorevler.length - bitenSayisi;

    function girisYap() {
    const temiz = nickInput.trim().toLowerCase();
    if (!temiz) return;
    localStorage.setItem("kullanici", temiz);
    setKullanici(temiz);
    setNickInput("");
  }

  function cikisYap() {
    localStorage.removeItem("kullanici");
    setKullanici("");
    setGorevler([]);
    setOneri("");
  }

  if (!kullanici) {
    return (
      <div
        style={{
          maxWidth: 420,
          margin: "80px auto",
          padding: 28,
          background: "#18181b",
          color: "#f4f4f5",
          borderRadius: 16,
          border: "1px solid #27272a",
          textAlign: "center",
        }}
      >
        <h1 style={{ margin: "0 0 8px" }}>AI Görev Yöneticisi</h1>
        <p style={{ color: "#a1a1aa", fontSize: 14, marginBottom: 20 }}>
          Kendi görev listene ulaşmak için kullanıcı adını yaz
        </p>
        <div style={{ display: "flex", gap: 8 }}>
          <input
            value={nickInput}
            onChange={(e) => setNickInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && girisYap()}
            placeholder="Örn: emir"
            style={{
              flex: 1,
              padding: "10px 14px",
              borderRadius: 10,
              border: "1px solid #3f3f46",
              background: "#09090b",
              color: "#f4f4f5",
              outline: "none",
            }}
          />
          <button
            onClick={girisYap}
            style={{
              padding: "10px 18px",
              borderRadius: 10,
              border: "none",
              background: "#6366f1",
              color: "#fff",
              fontWeight: 600,
              cursor: "pointer",
            }}
          >
            Giriş
          </button>
        </div>
      </div>
    );
  }

  return (
    <div
      style={{
        maxWidth: 640,
        margin: "40px auto",
        padding: 28,
        fontFamily: "system-ui, sans-serif",
        background: "#18181b",
        color: "#f4f4f5",
        borderRadius: 16,
        border: "1px solid #27272a",
        boxShadow: "0 20px 40px rgba(0,0,0,0.4)",
      }}
    >
      <h1 style={{ margin: "0 0 6px", fontSize: 28 }}>AI Görev Yöneticisi</h1>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 6 }}>
        <span style={{ color: "#a78bfa", fontSize: 13 }}>👤 {kullanici}</span>
        <button onClick={cikisYap} style={{ background: "transparent", border: "none", color: "#a1a1aa", cursor: "pointer", fontSize: 12 }}>
          Çıkış
        </button>
      </div>

      <p style={{ margin: "0 0 20px", color: "#a1a1aa", fontSize: 14 }}>
        {gorevler.length} toplam · {kalanSayisi} yapılacak · {bitenSayisi} bitti
      </p>

      <div style={{ display: "flex", gap: 8, marginBottom: 16 }}>
        <input
          value={yeniGorev}
          onChange={(e) => setYeniGorev(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && gorevEkle()}
          placeholder="Yeni görev yaz ve Enter'a bas..."
          style={{
            flex: 1,
            padding: "10px 14px",
            borderRadius: 10,
            border: "1px solid #3f3f46",
            background: "#09090b",
            color: "#f4f4f5",
            fontSize: 14,
            outline: "none",
          }}
        />
        <button
          onClick={gorevEkle}
          style={{
            padding: "10px 18px",
            borderRadius: 10,
            border: "none",
            background: "#6366f1",
            color: "#fff",
            fontWeight: 600,
            cursor: "pointer",
          }}
        >
          Ekle
        </button>
      </div>

      <div style={{ display: "flex", gap: 8, marginBottom: 16 }}>
        {(["tumu", "aktif", "bitti"] as Filtre[]).map((f) => (
          <button
            key={f}
            onClick={() => setFiltre(f)}
            style={{
              padding: "6px 12px",
              borderRadius: 8,
              border: "1px solid #3f3f46",
              background: filtre === f ? "#27272a" : "transparent",
              color: filtre === f ? "#fff" : "#a1a1aa",
              cursor: "pointer",
              fontSize: 13,
            }}
          >
            {f === "tumu" ? "Tümü" : f === "aktif" ? "Yapılacak" : "Bitti"}
          </button>
        ))}
      </div>

      <ul style={{ listStyle: "none", padding: 0, margin: 0 }}>
        {filtrelenmis.length === 0 ? (
          <li style={{ color: "#71717a", padding: "16px 0", textAlign: "center" }}>
            Bu görünümde görev yok.
          </li>
        ) : (
          filtrelenmis.map((g) => (
            <GorevItem
              key={g.id}
              gorev={g}
              onTamamla={gorevTamamla}
              onSil={gorevSil}
              onDuzenle={gorevDuzenle}
            />
          ))
        )}
      </ul>
              <div style={{ display: "flex", gap: 8, marginTop: 20 }}>
        <input
          value={hedef}
          onChange={(e) => setHedef(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && hedefParcala()}
          placeholder="Büyük hedef yaz (AI 4 göreve bölsün)..."
          style={{
            flex: 1,
            padding: "10px 14px",
            borderRadius: 10,
            border: "1px solid #3f3f46",
            background: "#09090b",
            color: "#f4f4f5",
            fontSize: 14,
            outline: "none",
          }}
        />
        <button
          onClick={hedefParcala}
          disabled={parcaliyor}
          style={{
            padding: "10px 16px",
            borderRadius: 10,
            border: "none",
            background: parcaliyor ? "#3f3f46" : "#7c3aed",
            color: "#fff",
            fontWeight: 600,
            cursor: parcaliyor ? "not-allowed" : "pointer",
          }}
        >
          {parcaliyor ? "Bölüyor..." : "AI ile Parçala"}
        </button>
      </div>
      <button
        onClick={oneriAl}
        disabled={yukleniyor}
        style={{
          marginTop: 20,
          width: "100%",
          padding: "12px 16px",
          borderRadius: 10,
          border: "none",
          background: yukleniyor ? "#3f3f46" : "linear-gradient(90deg, #6366f1, #8b5cf6)",
          color: "#fff",
          fontWeight: 600,
          cursor: yukleniyor ? "not-allowed" : "pointer",
          fontSize: 15,
        }}
      >
        {yukleniyor ? "Düşünüyor..." : "AI Öneri Al"}
      </button>

      {oneri && (
        <div
          style={{
            marginTop: 16,
            padding: 16,
            background: "#09090b",
            border: "1px solid #3f3f46",
            color: "#e4e4e7",
            borderRadius: 10,
            whiteSpace: "pre-wrap",
            lineHeight: 1.6,
            fontSize: 14,
          }}
        >
          {oneri}
        </div>
      )}
    </div>
  );
}

export default App;