import type { Gorev } from "../types";

interface Props {
  gorev: Gorev;
  onTamamla: (id: number) => void;
  onSil: (id: number) => void;
  onDuzenle: (id: number, eskiAd: string) => void;
}

export function GorevItem({ gorev, onTamamla, onSil, onDuzenle }: Props) {
  return (
    <li
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        padding: "12px 14px",
        marginBottom: 8,
        borderRadius: 10,
        background: "#09090b",
        border: "1px solid #27272a",
      }}
    >
      <span
        style={{
          textDecoration: gorev.bitti ? "line-through" : "none",
          color: gorev.bitti ? "#71717a" : "#f4f4f5",
        }}
      >
        {gorev.bitti ? "✓ " : "○ "}
        {gorev.ad}
      </span>
      <div style={{ display: "flex", gap: 6 }}>
        {!gorev.bitti && (
          <button
            onClick={() => onTamamla(gorev.id)}
            style={{
              padding: "6px 10px",
              borderRadius: 8,
              border: "none",
              background: "#16a34a",
              color: "#fff",
              cursor: "pointer",
              fontSize: 12,
            }}
          >
            Bitti
          </button>
        )}
        <button
          onClick={() => onDuzenle(gorev.id, gorev.ad)}
          style={{
            padding: "6px 10px",
            borderRadius: 8,
            border: "1px solid #3f3f46",
            background: "transparent",
            color: "#60a5fa",
            cursor: "pointer",
            fontSize: 12,
          }}
        >
          Düzenle
        </button>
        <button
          onClick={() => onSil(gorev.id)}
          style={{
            padding: "6px 10px",
            borderRadius: 8,
            border: "1px solid #3f3f46",
            background: "transparent",
            color: "#f87171",
            cursor: "pointer",
            fontSize: 12,
          }}
        >
          Sil
        </button>
      </div>
    </li>
  );
}