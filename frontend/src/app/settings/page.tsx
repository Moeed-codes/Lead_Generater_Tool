import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

export default function SettingsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Settings</h1>
        <p className="text-muted-foreground">Configure and manage your DevVerse AI Lead Intelligence workspace.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>AI Provider</CardTitle>
            <CardDescription>Model used to analyze websites and score leads.</CardDescription>
          </CardHeader>
          <CardContent>
            <Badge variant="outline">Gemini</Badge>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Business Discovery</CardTitle>
            <CardDescription>Source used to find and enrich businesses.</CardDescription>
          </CardHeader>
          <CardContent>
            <Badge variant="outline">Google Places</Badge>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}