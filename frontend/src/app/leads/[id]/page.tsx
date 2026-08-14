import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ExternalLink, Phone, MapPin, ArrowLeft } from "lucide-react";
import Link from "next/link";
import { LeadStatusManager } from "@/components/LeadStatusManager";
import { DeleteLeadButton } from "@/components/DeleteLeadButton";
import { OutreachGenerator } from "@/components/OutreachGenerator";
import { API_URL } from "@/lib/config";

type LeadDetail = {
  id: number;
  status: string;
  priority: string | null;
  score: number | null;
  business: {
    name: string;
    address: string | null;
    phone: string | null;
    website: string | null;
    rating: number | null;
    review_count: number | null;
  } | null;
  scores: {
    business_quality: number;
    website_opportunity: number;
    ai_opportunity: number;
    automation_opportunity: number;
    contactability: number;
    total_score: number;
    recommended_action: string | null;
  } | null;
};

export default async function LeadDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  let lead: LeadDetail | null = null;
  let fetchFailed = false;
  
  try {
    const res = await fetch(`${API_URL}/api/leads/${id}`, { cache: "no-store" });
    if (res.ok) {
      lead = await res.json();
    } else {
      fetchFailed = true;
    }
  } catch (error) {
    console.error("Could not fetch lead details", error);
    fetchFailed = true;
  }

  if (!lead || fetchFailed) {
    return (
      <div className="max-w-md mx-auto mt-16 text-center space-y-4">
        <h1 className="text-3xl font-bold tracking-tight">Lead not found</h1>
        <p className="text-muted-foreground">We could not find a lead with id #{id}. It may have been removed or is still being generated.</p>
        <Link href="/leads">
          <Button variant="outline" className="gap-2">
            <ArrowLeft className="w-4 h-4" />
            Back to Leads CRM
          </Button>
        </Link>
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-5xl mx-auto pb-10">
      <div className="flex justify-between items-start">
        <div>
          <Link href="/leads" className="inline-flex items-center gap-1.5 text-sm text-muted-foreground hover:text-foreground mb-3">
            <ArrowLeft className="w-4 h-4" />
            Back to Leads CRM
          </Link>
          <h1 className="text-3xl font-bold tracking-tight flex items-center space-x-3">
            <span>{lead.business?.name}</span>
            <Badge variant={lead.priority === 'HOT' ? 'destructive' : lead.priority === 'HIGH' ? 'default' : 'secondary'}>
              {lead.priority || 'PENDING'}
            </Badge>
          </h1>
          <div className="flex items-center space-x-4 mt-2 text-muted-foreground text-sm">
            <span className="flex items-center"><MapPin className="w-4 h-4 mr-1"/> {lead.business?.address}</span>
            {lead.business?.phone && <span className="flex items-center"><Phone className="w-4 h-4 mr-1"/> {lead.business.phone}</span>}
            {lead.business?.website && (
              <a href={lead.business.website} target="_blank" rel="noreferrer" className="flex items-center text-primary hover:underline">
                <ExternalLink className="w-4 h-4 mr-1"/> Website
              </a>
            )}
          </div>
        </div>
        <div className="text-right">
          <div className="text-5xl font-extrabold text-primary">{lead.score || 0}<span className="text-2xl text-muted-foreground">/100</span></div>
          <div className="mt-1 text-sm font-semibold">{lead.scores?.recommended_action || 'PENDING'}</div>
        </div>
      </div>

      <div className="grid grid-cols-3 gap-6">
        <div className="col-span-2 space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Why This Lead?</CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-2">
                <li className="flex items-start">
                  <span className="text-green-500 mr-2">✓</span>
                  <span>Google Rating: {lead.business?.rating} ({lead.business?.review_count} reviews)</span>
                </li>
                {lead.scores && lead.scores.website_opportunity > 5 && (
                  <li className="flex items-start">
                    <span className="text-green-500 mr-2">✓</span>
                    <span>High Website Opportunity (Needs modernization)</span>
                  </li>
                )}
                {lead.scores && lead.scores.ai_opportunity > 5 && (
                  <li className="flex items-start">
                    <span className="text-green-500 mr-2">✓</span>
                    <span>No AI Assistant / Automation detected</span>
                  </li>
                )}
              </ul>
            </CardContent>
          </Card>

          <Tabs defaultValue="outreach">
            <TabsList className="grid w-full grid-cols-2">
              <TabsTrigger value="outreach">Generate Outreach</TabsTrigger>
              <TabsTrigger value="script">Call Script</TabsTrigger>
            </TabsList>
            <TabsContent value="outreach" className="space-y-4">
              <Card>
                <CardHeader>
                  <CardTitle>Email / DM Generator</CardTitle>
                  <CardDescription>Generate a personalized outreach message based on this lead&apos;s business, reviews, and website findings.</CardDescription>
                </CardHeader>
                <CardContent>
                  <OutreachGenerator leadId={lead.id} businessName={lead.business?.name ?? ""} variant="outreach" />
                </CardContent>
              </Card>
            </TabsContent>
            <TabsContent value="script">
               <Card>
                <CardHeader>
                  <CardTitle>Cold Call Script</CardTitle>
                  <CardDescription>A consultative script for calling {lead.business?.name}.</CardDescription>
                </CardHeader>
                <CardContent>
                  <OutreachGenerator leadId={lead.id} businessName={lead.business?.name ?? ""} variant="script" />
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>

        </div>
        
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Score Breakdown</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4 text-sm">
              <div className="flex justify-between items-center">
                <span>Business Quality</span>
                <span className="font-semibold">{lead.scores?.business_quality || 0}/10</span>
              </div>
              <div className="flex justify-between items-center">
                <span>Website Opp.</span>
                <span className="font-semibold">{lead.scores?.website_opportunity || 0}/15</span>
              </div>
              <div className="flex justify-between items-center">
                <span>AI Opp.</span>
                <span className="font-semibold">{lead.scores?.ai_opportunity || 0}/15</span>
              </div>
              <div className="flex justify-between items-center">
                <span>Automation Opp.</span>
                <span className="font-semibold">{lead.scores?.automation_opportunity || 0}/15</span>
              </div>
              <div className="flex justify-between items-center">
                <span>Contactability</span>
                <span className="font-semibold">{lead.scores?.contactability || 0}/10</span>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>CRM Status</CardTitle>
            </CardHeader>
            <CardContent>
              <LeadStatusManager leadId={lead.id} currentStatus={lead.status} />
              <div className="mt-4 border-t pt-4">
                <DeleteLeadButton leadId={lead.id} leadName={lead.business?.name || "this lead"} redirectTo="/leads" className="w-full" />
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
