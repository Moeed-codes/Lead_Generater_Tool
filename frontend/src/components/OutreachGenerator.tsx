"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Loader2, Mail, Link2, Copy, Check, ExternalLink, Phone } from "lucide-react";
import { API_URL } from "@/lib/config";

type Mode = "EMAIL" | "LINKEDIN" | "CALL_SCRIPT";

export function OutreachGenerator({
  leadId,
  businessName,
  variant,
}: {
  leadId: number;
  businessName: string;
  variant: "outreach" | "script";
}) {
  const [content, setContent] = useState<string | null>(null);
  const [type, setType] = useState<Mode>("EMAIL");
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);

  const generate = async (mode: Mode) => {
    setLoading(true);
    setType(mode);
    try {
      const isScript = mode === "CALL_SCRIPT";
      const url = isScript
        ? `${API_URL}/api/leads/${leadId}/call-script`
        : `${API_URL}/api/leads/${leadId}/outreach`;
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: isScript ? "{}" : JSON.stringify({ method: mode }),
      });
      if (!res.ok) throw new Error("Generation failed");
      const data = await res.json();
      setContent(data.content);
    } catch (err) {
      console.error("Could not generate message", err);
      alert("Failed to generate. Make sure the backend is running.");
    } finally {
      setLoading(false);
    }
  };

  const copy = async () => {
    if (!content) return;
    try {
      await navigator.clipboard.writeText(content);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch (err) {
      console.error("Copy failed", err);
    }
  };

  const linkedinUrl = `https://www.linkedin.com/search/results/companies/?keywords=${encodeURIComponent(businessName)}`;
  const label =
    type === "CALL_SCRIPT" ? "Call Script" : type === "LINKEDIN" ? "LinkedIn DM" : "Email";

  return (
    <div>
      <div className="p-4 bg-muted/30 rounded-md border text-sm text-muted-foreground min-h-[150px] whitespace-pre-wrap">
        {loading ? (
          <div className="flex items-center justify-center h-[120px] gap-2 text-primary">
            <Loader2 className="w-5 h-5 animate-spin" />
            Generating {label.toLowerCase()}...
          </div>
        ) : content ? (
          <div>
            <div className="flex items-center justify-between mb-3">
              <span className="text-xs font-semibold uppercase tracking-wide text-muted-foreground">
                {label} Draft
              </span>
              <Button variant="outline" size="sm" onClick={copy} className="gap-1.5">
                {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
                {copied ? "Copied!" : "Copy"}
              </Button>
            </div>
            {content}
          </div>
        ) : (
          <div className="flex items-center justify-center h-[120px]">
            Click a button below to generate a message based on this lead&apos;s details.
          </div>
        )}
      </div>

      <div className="p-4 border-t flex flex-wrap gap-3">
        {variant === "outreach" ? (
          <>
            <Button variant="outline" onClick={() => generate("EMAIL")} disabled={loading} className="gap-2">
              <Mail className="w-4 h-4" />
              Generate Email
            </Button>
            <Button variant="outline" onClick={() => generate("LINKEDIN")} disabled={loading} className="gap-2">
              <Link2 className="w-4 h-4" />
              LinkedIn DM
            </Button>
            <a href={linkedinUrl} target="_blank" rel="noreferrer" className="ml-auto">
              <Button variant="outline" className="gap-2">
                <ExternalLink className="w-4 h-4" />
                Open on LinkedIn
              </Button>
            </a>
          </>
        ) : (
          <>
            <Button onClick={() => generate("CALL_SCRIPT")} disabled={loading} className="gap-2">
              <Phone className="w-4 h-4" />
              Generate Script
            </Button>
          </>
        )}
      </div>
    </div>
  );
}