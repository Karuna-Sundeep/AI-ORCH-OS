"use client";

import * as React from "react";
import { Pause, Play, RotateCcw, Square, StepForward } from "lucide-react";

import { controlExecution, OrchestrationControlAction } from "@/lib/api";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
  AlertDialogTrigger,
} from "@/components/ui/alert-dialog";

import type { OrchestrationTaskState } from "./TaskStatusCard";

function validActions(state: OrchestrationTaskState): OrchestrationControlAction[] {
  switch (state) {
    case "PLANNED":
    case "READY":
      return ["play"];
    case "IN_PROGRESS":
      return ["pause", "stop"];
    case "PAUSED":
      return ["resume", "stop"];
    case "FAILED":
      return ["retry", "stop"];
    default:
      return [];
  }
}

function label(action: OrchestrationControlAction) {
  switch (action) {
    case "play":
      return "Play";
    case "pause":
      return "Pause";
    case "resume":
      return "Resume";
    case "stop":
      return "Stop";
    case "retry":
      return "Retry";
  }
}

function Icon({ action }: { action: OrchestrationControlAction }) {
  switch (action) {
    case "play":
      return <Play className="size-4" />;
    case "pause":
      return <Pause className="size-4" />;
    case "resume":
      return <StepForward className="size-4" />;
    case "stop":
      return <Square className="size-4" />;
    case "retry":
      return <RotateCcw className="size-4" />;
  }
}

export function OrchestrationControls({
  executionId,
  state,
  onAfterAction,
  className,
  variant = "inline",
}: {
  executionId: string;
  state: OrchestrationTaskState;
  onAfterAction?: () => void;
  className?: string;
  variant?: "inline" | "compact";
}) {
  const actions = validActions(state);
  const [busyAction, setBusyAction] = React.useState<OrchestrationControlAction | null>(
    null,
  );

  async function run(action: OrchestrationControlAction) {
    setBusyAction(action);
    try {
      await controlExecution(executionId, action);
    } finally {
      setBusyAction(null);
      onAfterAction?.();
    }
  }

  if (actions.length === 0) return null;

  const buttonSize = variant === "compact" ? "icon" : "sm";

  return (
    <div className={cn("flex items-center gap-2", className)}>
      {actions.includes("play") ? (
        <Button
          size={buttonSize}
          variant="secondary"
          onClick={() => run("play")}
          disabled={busyAction !== null}
          title="Play"
        >
          <Icon action="play" />
          {variant === "inline" ? <span className="ml-2">Play</span> : null}
        </Button>
      ) : null}

      {actions.includes("pause") ? (
        <Button
          size={buttonSize}
          variant="outline"
          onClick={() => run("pause")}
          disabled={busyAction !== null}
          title="Pause"
        >
          <Icon action="pause" />
          {variant === "inline" ? <span className="ml-2">Pause</span> : null}
        </Button>
      ) : null}

      {actions.includes("resume") ? (
        <Button
          size={buttonSize}
          variant="outline"
          onClick={() => run("resume")}
          disabled={busyAction !== null}
          title="Resume"
        >
          <Icon action="resume" />
          {variant === "inline" ? <span className="ml-2">Resume</span> : null}
        </Button>
      ) : null}

      {actions.includes("stop") ? (
        <AlertDialog>
          <AlertDialogTrigger asChild>
            <Button
              size={buttonSize}
              variant="destructive"
              disabled={busyAction !== null}
              title="Stop"
            >
              <Icon action="stop" />
              {variant === "inline" ? <span className="ml-2">Stop</span> : null}
            </Button>
          </AlertDialogTrigger>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>Stop execution?</AlertDialogTitle>
              <AlertDialogDescription>
                This will request a stop for execution{" "}
                <span className="font-mono">{executionId}</span>. This action is
                intended to be governance-safe and deliberate.
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>Cancel</AlertDialogCancel>
              <AlertDialogAction onClick={() => run("stop")}>
                Stop
              </AlertDialogAction>
            </AlertDialogFooter>
          </AlertDialogContent>
        </AlertDialog>
      ) : null}

      {actions.includes("retry") ? (
        <AlertDialog>
          <AlertDialogTrigger asChild>
            <Button
              size={buttonSize}
              variant="outline"
              disabled={busyAction !== null}
              title="Retry"
            >
              <Icon action="retry" />
              {variant === "inline" ? <span className="ml-2">{label("retry")}</span> : null}
            </Button>
          </AlertDialogTrigger>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>Retry execution?</AlertDialogTitle>
              <AlertDialogDescription>
                This will request a retry for{" "}
                <span className="font-mono">{executionId}</span>. Only retry when
                the failure mode is understood and retry is permitted by policy.
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>Cancel</AlertDialogCancel>
              <AlertDialogAction onClick={() => run("retry")}>
                Retry
              </AlertDialogAction>
            </AlertDialogFooter>
          </AlertDialogContent>
        </AlertDialog>
      ) : null}
    </div>
  );
}

