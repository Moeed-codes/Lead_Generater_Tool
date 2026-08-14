"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Trash2, Loader2 } from "lucide-react";
import { API_URL } from "@/lib/config";

export function DeleteLeadButton({
  leadId,
  leadName,
  redirectTo,
  className,
}: {
  leadId: number;
  leadName: string;
  redirectTo?: string;
  className?: string;
}) {
  const router = useRouter();
  const [loading, setLoading] = useState(false);

  const handleDelete = async () => {
    if (!window.confirm(`Remove "${leadName}" from Leads CRM?\n\nThis cannot be undone.`)) return;
    setLoading(true);
    try {
      const res = await fetch(`${API_URL}/api/leads/${leadId}`, { method: "DELETE" });
      if (!res.ok) throw new Error("Delete failed");
      if (redirectTo) {
        router.push(redirectTo);
      }
      router.refresh();
    } catch (err) {
      console.error("Could not delete lead", err);
      alert("Failed to remove lead. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Button
      variant="ghost"
      size="sm"
      onClick={handleDelete}
      disabled={loading}
      className={`gap-1.5 text-destructive hover:text-destructive hover:bg-destructive/10 ${className ?? ""}`}
    >
      {loading ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Trash2 className="w-3.5 h-3.5" />}
      Remove
    </Button>
  );
}